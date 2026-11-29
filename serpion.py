import requests
from typing import Optional, Dict, Any


class SerpionError(Exception):
    """Serpion API tarafından döndürülen özel hata sınıfı."""
    def __init__(self, status_code: int, message: str, retry_after: Optional[str] = None):
        self.status_code = status_code
        self.message = message
        self.retry_after = retry_after
        super().__init__(f"[{status_code}] {message}")


class SerpionClient:
    """
    Resmi Serpion SERP API Python İstemcisi.
    Dokümantasyon: https://serpion.space/docs
    """

    def __init__(self, api_key: str, base_url: str = "https://serpion.space/api/v1", timeout: int = 30):
        if not api_key:
            raise ValueError("API anahtarı (srp_live_...) zorunludur.")
        self.api_key = api_key
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout
        self.session = requests.Session()
        self.session.headers.update({
            "Authorization": f"Bearer {self.api_key}",
            "Accept": "application/json",
            "User-Agent": "serpion-python/1.0.0"
        })

    def _request(self, endpoint: str, params: Dict[str, Any]) -> Dict[str, Any]:
        clean_params = {k: v for k, v in params.items() if v is not None}
        url = f"{self.base_url}/{endpoint}"
        response = self.session.get(url, params=clean_params, timeout=self.timeout)

        if response.status_code != 200:
            error_messages = {
                400: "Eksik veya geçersiz parametre (q 1-500 karakter, pages 1-3 olmalı).",
                401: "Geçersiz veya eksik API anahtarı (Authorization: Bearer).",
                402: "Yetersiz bakiye/kredi. Lütfen hesabınıza kredi yükleyin.",
                403: "Hesap askıya alındı. Destek ekibiyle iletişime geçin.",
                429: "Dakikalık istek limiti (RPM) aşıldı.",
                502: "Üst SERP işçisine ulaşılamadı (Kredi düşülmedi).",
                503: "Bakım modu aktif, lütfen kısa süre sonra tekrar deneyin."
            }
            msg = error_messages.get(response.status_code, response.text)
            retry_after = response.headers.get("Retry-After")
            raise SerpionError(response.status_code, msg, retry_after=retry_after)

        return response.json()

    # --- Arama & Genel SERP Uç Noktaları ---

    def search(
        self,
        q: str,
        pages: int = 1,
        hl: Optional[str] = None,
        gl: Optional[str] = None,
        location: Optional[str] = None,
        **kwargs: Any
    ) -> Dict[str, Any]:
        """Google organik arama sonuçlarını çeker (/api/v1/search.php)."""
        return self._request("search.php", {"q": q, "pages": pages, "hl": hl, "gl": gl, "location": location, **kwargs})

    def serp(self, q: str, hl: Optional[str] = None, gl: Optional[str] = None, location: Optional[str] = None, **kwargs: Any) -> Dict[str, Any]:
        """Ham SERP verilerini çeker (/api/v1/serp.php)."""
        return self._request("serp.php", {"q": q, "hl": hl, "gl": gl, "location": location, **kwargs})

    def ai_overview(self, q: str, hl: Optional[str] = None, gl: Optional[str] = None, **kwargs: Any) -> Dict[str, Any]:
        """Google AI Overview (Yapay Zeka Özeti) sonuçlarını çeker (/api/v1/ai-overview.php)."""
        return self._request("ai-overview.php", {"q": q, "hl": hl, "gl": gl, **kwargs})

    def autocomplete(self, q: str, hl: Optional[str] = None, gl: Optional[str] = None, **kwargs: Any) -> Dict[str, Any]:
        """Google otomatik tamamlama önerilerini çeker (/api/v1/autocomplete.php)."""
        return self._request("autocomplete.php", {"q": q, "hl": hl, "gl": gl, **kwargs})

    # --- Dikey Arama Uç Noktaları (Vertical Endpoints) ---

    def images(self, q: str, limit: int = 20, hl: Optional[str] = None, gl: Optional[str] = None, location: Optional[str] = None, **kwargs: Any) -> Dict[str, Any]:
        """Google Görseller sonuçlarını çeker (/api/v1/images.php)."""
        return self._request("images.php", {"q": q, "limit": limit, "hl": hl, "gl": gl, "location": location, **kwargs})

    def videos(self, q: str, limit: int = 20, hl: Optional[str] = None, gl: Optional[str] = None, location: Optional[str] = None, **kwargs: Any) -> Dict[str, Any]:
        """Google Videolar sonuçlarını çeker (/api/v1/videos.php)."""
        return self._request("videos.php", {"q": q, "limit": limit, "hl": hl, "gl": gl, "location": location, **kwargs})

    def news(self, q: str, limit: int = 20, hl: Optional[str] = None, gl: Optional[str] = None, location: Optional[str] = None, **kwargs: Any) -> Dict[str, Any]:
        """Google Haberler sonuçlarını çeker (/api/v1/news.php)."""
        return self._request("news.php", {"q": q, "limit": limit, "hl": hl, "gl": gl, "location": location, **kwargs})

    def shopping(self, q: str, limit: int = 20, hl: Optional[str] = None, gl: Optional[str] = None, location: Optional[str] = None, **kwargs: Any) -> Dict[str, Any]:
        """Google Alışveriş sonuçlarını çeker (/api/v1/shopping.php)."""
        return self._request("shopping.php", {"q": q, "limit": limit, "hl": hl, "gl": gl, "location": location, **kwargs})

    def maps(self, q: str, limit: int = 20, hl: Optional[str] = None, gl: Optional[str] = None, location: Optional[str] = None, **kwargs: Any) -> Dict[str, Any]:
        """Google Haritalar sonuçlarını çeker (/api/v1/maps.php)."""
        return self._request("maps.php", {"q": q, "limit": limit, "hl": hl, "gl": gl, "location": location, **kwargs})

    def places(self, q: str, limit: int = 20, hl: Optional[str] = None, gl: Optional[str] = None, location: Optional[str] = None, **kwargs: Any) -> Dict[str, Any]:
        """Yerel işletme ve mekan sonuçlarını çeker (/api/v1/places.php)."""
        return self._request("places.php", {"q": q, "limit": limit, "hl": hl, "gl": gl, "location": location, **kwargs})

    def reviews(self, q: str, limit: int = 20, hl: Optional[str] = None, gl: Optional[str] = None, **kwargs: Any) -> Dict[str, Any]:
        """İşletme yorumlarını çeker (/api/v1/reviews.php)."""
        return self._request("reviews.php", {"q": q, "limit": limit, "hl": hl, "gl": gl, **kwargs})

    def scholar(self, q: str, limit: int = 20, hl: Optional[str] = None, **kwargs: Any) -> Dict[str, Any]:
        """Google Akademik (Scholar) makale sonuçlarını çeker (/api/v1/scholar.php)."""
        return self._request("scholar.php", {"q": q, "limit": limit, "hl": hl, **kwargs})

    def patents(self, q: str, limit: int = 20, hl: Optional[str] = None, **kwargs: Any) -> Dict[str, Any]:
        """Google Patentler sonuçlarını çeker (/api/v1/patents.php)."""
        return self._request("patents.php", {"q": q, "limit": limit, "hl": hl, **kwargs})

    # --- URL Tabanlı Uç Noktalar ---

    def lens(self, url: str, hl: Optional[str] = None, gl: Optional[str] = None, **kwargs: Any) -> Dict[str, Any]:
        """Görsel URL'si üzerinden Google Lens araması yapar (/api/v1/lens.php)."""
        return self._request("lens.php", {"url": url, "hl": hl, "gl": gl, **kwargs})

    def webpage(self, url: str, **kwargs: Any) -> Dict[str, Any]:
        """Hedef web sayfasının temizlenmiş içeriğini çeker (/api/v1/webpage.php)."""
        return self._request("webpage.php", {"url": url, **kwargs})

    def resolve(self, url: str, **kwargs: Any) -> Dict[str, Any]:
        """Yönlendirmeli URL'lerin nihai hedef adresini çözer (/api/v1/resolve.php)."""
        return self._request("resolve.php", {"url": url, **kwargs})
