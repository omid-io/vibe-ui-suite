"""
vibe_core.asset_director — Media Composition & Asset Direction Engine (v4.4.0)
Directs responsive aspect ratios, curated high-resolution editorial photography,
and tactile image framing across all 24 canonical industry domains with zero domain-key mismatches.
Demarcates placeholders transparently as synthetic slots awaiting source assets while
providing rich, domain-calibrated visual inspiration via high-fidelity Unsplash editorial photography.
"""

from typing import Dict, Any, Optional
from html import escape as html_escape
from urllib.parse import urlsplit

class AssetDirector:
    # Data-first products should not receive stock photography as a decorative default.
    PHOTOLESS_DEFAULT_HERO_DOMAINS = {
        "fintech_banking", "crypto_trading_web3", "devops_cloud_terminal",
        "saas_b2b_enterprise", "ai_developer_platform", "logistics_supply_chain",
        "cybersecurity_identity_auth",
    }

    """
    Directs visual asset composition, responsive aspect ratios, and curated editorial photography.
    Ensures media containers adhere to luxury editorial standards: WCAG AAA contrast overlays,
    proper object-fit, responsive aspect ratios, and domain-appropriate photography for all 24 canonical domains.
    """

    # Domain media specifications with curated high-resolution Unsplash photography
    DOMAIN_MEDIA_SPECS: Dict[str, Dict[str, Any]] = {
        "beauty_clinical_wellness": {
            "aspect_ratio": "aspect-[4/5] sm:aspect-[3/4]",
            "role": "clinical_portrait",
            "overlay_style": "subtle_vignette",
            "caption": "Clinical Outcome Visual Slot (Laser Rejuvenation Protocol)",
            "unsplash_url": "https://images.unsplash.com/photo-1629909613654-28e377c37b09?auto=format&fit=crop&w=1200&q=80"
        },
        "fintech_banking": {
            "aspect_ratio": "aspect-[16/9] sm:aspect-[16/10]",
            "role": "capital_portfolio",
            "overlay_style": "subtle_financial_grid",
            "caption": "Smart Capital Allocation & Real-Time Liquidity Chart",
            "unsplash_url": "https://images.unsplash.com/photo-1642543492481-44e81e3914a7?auto=format&fit=crop&w=1200&q=80"
        },
        "crypto_trading_web3": {
            "aspect_ratio": "aspect-[16/9] sm:aspect-[21/9]",
            "role": "orderbook_depth",
            "overlay_style": "cyber_matrix_glow",
            "caption": "Aggregated Liquidity Depth & Low-Slippage Routing Matrix",
            "unsplash_url": "https://images.unsplash.com/photo-1639762681485-074b7f938ba0?auto=format&fit=crop&w=1200&q=80"
        },
        "devops_cloud_terminal": {
            "aspect_ratio": "aspect-[16/10] sm:aspect-[16/9]",
            "role": "cluster_topology",
            "overlay_style": "terminal_hud_scanline",
            "caption": "Multi-Region Kubernetes Pod Topology & Egress Flow",
            "unsplash_url": "https://images.unsplash.com/photo-1558494949-ef010cbdcc31?auto=format&fit=crop&w=1200&q=80"
        },
        "saas_b2b_enterprise": {
            "aspect_ratio": "aspect-[16/9] sm:aspect-[16/10]",
            "role": "enterprise_dashboard",
            "overlay_style": "corporate_clean_surface",
            "caption": "Unified Enterprise Orchestration & Provisioning Suite",
            "unsplash_url": "https://images.unsplash.com/photo-1460925895917-afdab827c52f?auto=format&fit=crop&w=1200&q=80"
        },
        "ai_developer_platform": {
            "aspect_ratio": "aspect-[16/9] sm:aspect-[21/9]",
            "role": "neural_latent_canvas",
            "overlay_style": "deep_space_spectrum",
            "caption": "Transformer Attention Map & Cluster Latency Telemetry",
            "unsplash_url": "https://images.unsplash.com/photo-1618005182384-a83a8bd57fbe?auto=format&fit=crop&w=1200&q=80"
        },
        "food_restaurant_cafe": {
            "aspect_ratio": "aspect-[16/9] sm:aspect-[4/3]",
            "role": "sensory_food_editorial",
            "overlay_style": "warm_atmospheric_gradient",
            "caption": "Signature Seasonal Degustation Menu Presentation",
            "unsplash_url": "https://images.unsplash.com/photo-1555396273-367ea4eb4db5?auto=format&fit=crop&w=1200&q=80"
        },
        "real_estate_architecture": {
            "aspect_ratio": "aspect-[16/9] sm:aspect-[3/2]",
            "role": "architectural_perspective",
            "overlay_style": "specular_floorplan_tint",
            "caption": "Prime Residential Penthouse Portfolio & Skyline View",
            "unsplash_url": "https://images.unsplash.com/photo-1600585154340-be6161a56a0c?auto=format&fit=crop&w=1200&q=80"
        },
        "healthcare_hospital_medical": {
            "aspect_ratio": "aspect-[4/3] sm:aspect-[16/10]",
            "role": "clinical_diagnostic",
            "overlay_style": "sterile_clinical_soft",
            "caption": "FHIR-Compliant Electronic Health Record & Tele-Triage",
            "unsplash_url": "https://images.unsplash.com/photo-1519494026892-80bbd2d6fd0d?auto=format&fit=crop&w=1200&q=80"
        },
        "education_edtech_lms": {
            "aspect_ratio": "aspect-[16/9] sm:aspect-[16/10]",
            "role": "curriculum_interactive",
            "overlay_style": "educational_focus_glow",
            "caption": "Adaptive Learning Graph & Mastery Certification Track",
            "unsplash_url": "https://images.unsplash.com/photo-1523240795612-9a054b0db644?auto=format&fit=crop&w=1200&q=80"
        },
        "creative_portfolio_agency": {
            "aspect_ratio": "aspect-[16/10] sm:aspect-[3/2]",
            "role": "editorial_case_study",
            "overlay_style": "minimal_high_contrast",
            "caption": "Award-Winning Brand Identity & Design System Deliverable",
            "unsplash_url": "https://images.unsplash.com/photo-1507238691740-187a5b1d37b8?auto=format&fit=crop&w=1200&q=80"
        },
        "ecommerce_luxury_fashion": {
            "aspect_ratio": "aspect-square sm:aspect-[4/5]",
            "role": "atelier_lookbook",
            "overlay_style": "editorial_soft_shadow",
            "caption": "Handcrafted Bespoke Atelier Collection • Limited Edition",
            "unsplash_url": "https://images.unsplash.com/photo-1539109136881-3be0616acf4b?auto=format&fit=crop&w=1200&q=80"
        },
        "ecommerce_mass_market": {
            "aspect_ratio": "aspect-square sm:aspect-[4/3]",
            "role": "product_catalog_showcase",
            "overlay_style": "high_fidelity_storefront",
            "caption": "Dynamic Catalog Showcase with Tiered Volume Discounts",
            "unsplash_url": "https://images.unsplash.com/photo-1441986300917-64674bd600d8?auto=format&fit=crop&w=1200&q=80"
        },
        "media_editorial_magazine": {
            "aspect_ratio": "aspect-[3/4] sm:aspect-[4/5]",
            "role": "longform_journalism",
            "overlay_style": "monochrome_editorial",
            "caption": "Investigative Edition Cover • Independent Journalism",
            "unsplash_url": "https://images.unsplash.com/photo-1505373877841-8d25f7d46678?auto=format&fit=crop&w=1200&q=80"
        },
        "travel_hospitality_tourism": {
            "aspect_ratio": "aspect-[16/9] sm:aspect-[3/2]",
            "role": "destination_panoramic",
            "overlay_style": "golden_hour_vignette",
            "caption": "Exclusive Coastal Villa Retreat & Private Heliport",
            "unsplash_url": "https://images.unsplash.com/photo-1566073771259-6a8506099945?auto=format&fit=crop&w=1200&q=80"
        },
        "legal_compliance_law": {
            "aspect_ratio": "aspect-[16/9] sm:aspect-[4/3]",
            "role": "statutory_compliance",
            "overlay_style": "sober_navy_tint",
            "caption": "Cross-Border Regulatory Compliance & Audit Assurance",
            "unsplash_url": "https://images.unsplash.com/photo-1589829545856-d10d557cf95f?auto=format&fit=crop&w=1200&q=80"
        },
        "gaming_entertainment_streaming": {
            "aspect_ratio": "aspect-[16/9] sm:aspect-[21/9]",
            "role": "gameplay_cinematic",
            "overlay_style": "neon_raytraced_accent",
            "caption": "Real-Time 4K Raytraced Stream & Sub-Millisecond Tickrate",
            "unsplash_url": "https://images.unsplash.com/photo-1542751371-adc38448a05e?auto=format&fit=crop&w=1200&q=80"
        },
        "automotive_ev_mobility": {
            "aspect_ratio": "aspect-[16/9] sm:aspect-[21/9]",
            "role": "aerodynamic_chassis",
            "overlay_style": "edge_glow_ambient",
            "caption": "Silicon-Carbide 800V Powertrain & Telemetry Matrix",
            "unsplash_url": "https://images.unsplash.com/photo-1617814076367-b759c7d7e738?auto=format&fit=crop&w=1200&q=80"
        },
        "logistics_supply_chain": {
            "aspect_ratio": "aspect-[16/9] sm:aspect-[16/10]",
            "role": "supply_telematics",
            "overlay_style": "fleet_corridor_tint",
            "caption": "Autonomous Global Freight Corridor & Fleet Tracking",
            "unsplash_url": "https://images.unsplash.com/photo-1586528116311-ad8dd3c8310d?auto=format&fit=crop&w=1200&q=80"
        },
        "energy_greentech_sustainability": {
            "aspect_ratio": "aspect-[16/9] sm:aspect-[3/2]",
            "role": "renewable_grid",
            "overlay_style": "clean_solar_glow",
            "caption": "Megawatt Solar Array & Battery Energy Storage System (BESS)",
            "unsplash_url": "https://images.unsplash.com/photo-1497435334941-8c899ee9e8e9?auto=format&fit=crop&w=1200&q=80"
        },
        "nonprofit_charity_social": {
            "aspect_ratio": "aspect-[16/9] sm:aspect-[4/3]",
            "role": "humanitarian_impact",
            "overlay_style": "warm_compassion_tint",
            "caption": "On-the-Ground Direct Clean Water Installation & Solar Pump",
            "unsplash_url": "https://images.unsplash.com/photo-1488521787991-ed7bbaae773c?auto=format&fit=crop&w=1200&q=80"
        },
        "personal_branding_creator": {
            "aspect_ratio": "aspect-[4/5] sm:aspect-[1/1]",
            "role": "creator_signature",
            "overlay_style": "editorial_soft_studio",
            "caption": "Curated Thought-Leadership Digest & Audio Studio Edition",
            "unsplash_url": "https://images.unsplash.com/photo-1534528741775-53994a69daeb?auto=format&fit=crop&w=1200&q=80"
        },
        "cybersecurity_identity_auth": {
            "aspect_ratio": "aspect-[16/9] sm:aspect-[21/9]",
            "role": "zero_trust_matrix",
            "overlay_style": "crimson_threat_grid",
            "caption": "Continuous Behavioral Anomaly Detection & Zero-Trust Shield",
            "unsplash_url": "https://images.unsplash.com/photo-1563986768609-322da13575f3?auto=format&fit=crop&w=1200&q=80"
        },
        "beauty_salon_studio": {
            "aspect_ratio": "aspect-[4/5] sm:aspect-[3/4]",
            "role": "beauty_atelier",
            "overlay_style": "editorial_soft_studio",
            "caption": "Beauty studio editorial media slot",
            "unsplash_url": None
        },
        "general_modern_saas": {
            "aspect_ratio": "aspect-[16/9] sm:aspect-[16/10]",
            "role": "workflow_orchestration",
            "overlay_style": "subtle_gradient",
            "caption": "Autonomous Multi-Agent Workflow Engine & Automation Matrix",
            "unsplash_url": "https://images.unsplash.com/photo-1551288049-bebda4e38f71?auto=format&fit=crop&w=1200&q=80"
        }
    }

    # Legacy / Alternative Domain Aliases
    DOMAIN_ALIASES: Dict[str, str] = {
        "beauty_salon": "beauty_salon_studio",
        "ecommerce_luxury_retail": "ecommerce_luxury_fashion",
        "real_estate_proptech": "real_estate_architecture",
        "automotive_mobility": "automotive_ev_mobility",
        "creative_agency_portfolio": "creative_portfolio_agency",
        "architecture_interior": "real_estate_architecture",
    }

    DEFAULT_MEDIA_SPEC: Dict[str, Any] = {
        "aspect_ratio": "aspect-[16/9] sm:aspect-[16/10]",
        "role": "contextual_overview",
        "overlay_style": "subtle_gradient",
        "caption": "Interactive Domain Blueprint Showcase",
        "unsplash_url": "https://images.unsplash.com/photo-1618005182384-a83a8bd57fbe?auto=format&fit=crop&w=1200&q=80"
    }

    def get_media_spec(self, domain_id: str) -> Dict[str, Any]:
        """Resolves the editorial media specification for a given domain."""
        canonical_id = self.DOMAIN_ALIASES.get(domain_id, domain_id)
        spec = dict(self.DOMAIN_MEDIA_SPECS.get(canonical_id, self.DEFAULT_MEDIA_SPEC))
        spec["canonical_id"] = canonical_id
        spec["hero_webp"] = f"assets/curated_webp/{canonical_id}_hero.webp"
        spec["card_webp"] = f"assets/curated_webp/{canonical_id}_card.webp"
        return spec

    @staticmethod
    def _validate_media_url(value: Any) -> tuple[Optional[str], Optional[str]]:
        """Allow secure remote images or project-local assets; reject executable/ambiguous URLs."""
        raw = str(value or "").strip()
        if not raw:
            return None, "missing_url"
        if any(ord(char) < 32 for char in raw) or any(char.isspace() for char in raw):
            return None, "whitespace_or_control_character"
        if any(char in raw for char in ('"', "'", "<", ">", "\\")):
            return None, "unsafe_attribute_character"
        try:
            parsed = urlsplit(raw)
        except ValueError:
            return None, "malformed_url"
        if parsed.scheme:
            if parsed.scheme.lower() != "https" or not parsed.hostname:
                return None, "only_https_remote_assets_are_allowed"
            if parsed.username or parsed.password:
                return None, "embedded_credentials_not_allowed"
            return raw, None
        if raw.startswith("//"):
            return None, "protocol_relative_url_not_allowed"
        path = parsed.path
        allowed_local = path.startswith("/assets/") or path.startswith("assets/") or path.startswith("./assets/")
        if not allowed_local:
            return None, "local_url_must_reference_assets_directory"
        if any(part == ".." for part in path.split("/")):
            return None, "path_traversal_not_allowed"
        return raw, None

    @staticmethod
    def _media_identity(asset: Dict[str, Any]) -> tuple[str, str]:
        asset_id = str(asset.get("asset_id") or asset.get("photo_id") or "").strip().lower()
        url = str(asset.get("url") or asset.get("src") or "").strip()
        url_identity = url.split("?", 1)[0].split("#", 1)[0].rstrip("/").lower()
        return asset_id, url_identity

    def build_media_plan(
        self,
        domain_id: str,
        media_manifest: Optional[Dict[str, Any]] = None
    ) -> Dict[str, Any]:
        """Allocate unique media assets by visual role and reject duplicate identities."""
        spec = self.get_media_spec(domain_id)
        supplied = media_manifest or {}
        slots_input = supplied.get("slots", supplied)
        if not isinstance(slots_input, dict):
            slots_input = {}
        slots: Dict[str, Any] = {
            "hero": None, "services": [], "portfolio": [], "team": [],
            "before": None, "after": None
        }
        seen_ids, seen_urls = set(), set()
        rejected_duplicates = []
        rejected_invalid_assets = []
        unique_count = 0

        def accept(role: str, value: Any) -> Optional[Dict[str, Any]]:
            nonlocal unique_count
            if not value:
                return None
            candidate = {"url": value} if isinstance(value, str) else dict(value) if isinstance(value, dict) else None
            if not candidate:
                return None
            raw_url = candidate.get("url") or candidate.get("src") or ""
            url, url_error = self._validate_media_url(raw_url)
            asset_id = str(candidate.get("asset_id") or candidate.get("photo_id") or "").strip()
            if url_error:
                rejected_invalid_assets.append({
                    "role": role, "asset_id": asset_id or None, "reason": url_error
                })
                return None
            identity_id, identity_url = self._media_identity({"asset_id": asset_id, "url": url})
            if (identity_id and identity_id in seen_ids) or (identity_url and identity_url in seen_urls):
                rejected_duplicates.append({"role": role, "asset_id": asset_id or None, "url": url or None})
                return None
            if identity_id:
                seen_ids.add(identity_id)
            if identity_url:
                seen_urls.add(identity_url)
            unique_count += 1
            provenance = {
                key: str(candidate.get(key) or "").strip()
                for key in ("source", "source_url", "license", "creator", "attribution")
                if str(candidate.get(key) or "").strip()
            }
            return {
                "asset_id": asset_id or None,
                "url": url,
                "alt": str(candidate.get("alt") or ""),
                "role": role,
                "provenance": provenance,
                "provenance_status": "declared" if provenance else "unspecified",
            }

        hero_input = slots_input.get("hero")
        canonical_domain = spec.get("canonical_id", domain_id)
        allow_default_photo = canonical_domain not in self.PHOTOLESS_DEFAULT_HERO_DOMAINS
        if hero_input is None and allow_default_photo:
            hero_input = {
                "asset_id": spec.get("photo_id"),
                "url": spec.get("unsplash_url"),
                "alt": spec.get("alt") or spec.get("caption", ""),
                "source": "domain_default_catalog",
                "source_url": spec.get("unsplash_url"),
            } if spec.get("unsplash_url") else None
        slots["hero"] = accept("hero", hero_input)

        for role in ("services", "portfolio", "team"):
            candidates = slots_input.get(role, []) or []
            if not isinstance(candidates, list):
                candidates = [candidates]
            for candidate in candidates:
                accepted = accept(role, candidate)
                if accepted:
                    slots[role].append(accepted)

        pair = slots_input.get("before_after") or {}
        if isinstance(pair, dict):
            before = accept("before", pair.get("before"))
            after = accept("after", pair.get("after"))
            # A Before/After comparison exists only when two distinct assets are supplied.
            if before and after:
                slots["before"], slots["after"] = before, after

        return {
            "domain": domain_id,
            "slots": slots,
            "rejected_duplicates": rejected_duplicates,
            "rejected_invalid_assets": rejected_invalid_assets,
            "default_hero_policy": "disabled" if not allow_default_photo else "domain_photography",
            "unique_asset_count": unique_count,
        }

    def get_webp_path(self, domain_id: str, slot: str = "hero") -> str:
        """Returns relative path to local curated WebP asset."""
        canonical_id = self.DOMAIN_ALIASES.get(domain_id, domain_id)
        if canonical_id not in self.DOMAIN_MEDIA_SPECS:
            canonical_id = "general_modern_saas"
        return f"assets/curated_webp/{canonical_id}_{slot}.webp"

    def generate_media_container_jsx(
        self,
        domain_id: str,
        style_name: str = "clean_stripe",
        is_rtl: bool = False,
        media_plan: Optional[Dict[str, Any]] = None,
        slot: str = "hero"
    ) -> str:
        """Generate an accessible media frame from a unique, role-assigned asset."""
        spec = self.get_media_spec(domain_id)
        aspect = spec["aspect_ratio"]
        caption = spec.get("caption", "Curated visual identity")
        plan = media_plan or self.build_media_plan(domain_id)
        asset = (plan.get("slots") or {}).get(slot)
        if isinstance(asset, list):
            asset = asset[0] if asset else None
        image_url = asset.get("url") if isinstance(asset, dict) else None
        image_alt = (asset.get("alt") or caption) if isinstance(asset, dict) else caption
        asset_id = (asset.get("asset_id") or "") if isinstance(asset, dict) else ""
        safe_image_url = html_escape(str(image_url), quote=True) if image_url else ""
        safe_image_alt = html_escape(str(image_alt), quote=True)
        safe_asset_id = html_escape(str(asset_id), quote=True)
        safe_caption = html_escape(str(caption))
        curated_url = str(spec.get("unsplash_url") or "").split("?", 1)[0].rstrip("/")
        selected_url = str(image_url or "").split("?", 1)[0].rstrip("/")
        is_curated_asset = bool(selected_url and curated_url and selected_url == curated_url)
        hero_webp = spec.get("hero_webp") if is_curated_asset else None
        loading = "eager" if slot == "hero" else "lazy"
        fetch_priority = ' fetchPriority="high"' if slot == "hero" else ""

        if style_name == "full_bleed":
            border_cls = "border-0 rounded-none shadow-none"
        elif style_name == "neobrutalism":
            border_cls = "border-2 border-black shadow-[4px_4px_0px_#000000] rounded-none"
        elif style_name == "quiet_luxury":
            border_cls = "border border-stone-200/60 dark:border-stone-800/60 rounded-2xl shadow-sm"
        elif style_name in ["terminal_hud", "data_dense_terminal"]:
            border_cls = "border border-emerald-500/40 font-mono rounded-none"
        else:
            border_cls = "border border-zinc-200/80 dark:border-zinc-800/80 rounded-2xl shadow-sm"

        image_markup = ""
        if image_url:
            picture_source = f'<source srcSet="{hero_webp}" type="image/webp" />' if hero_webp else ""
            image_markup = (
                f'<picture className="absolute inset-0 w-full h-full">{picture_source}'
                f'<img src="{safe_image_url}" data-asset-id="{safe_asset_id}" alt="{safe_image_alt}" '
                f'loading="{loading}"{fetch_priority} decoding="async" '
                f'className="w-full h-full object-cover transition-transform duration-700 ease-out group-hover:scale-105 opacity-80" />'
                f'</picture>'
            )
        else:
            image_markup = (
                '<div className="absolute inset-0 flex items-center justify-center '
                'bg-gradient-to-br from-stone-100 to-stone-200 dark:from-stone-900 dark:to-stone-800">'
                '<span className="text-xs tracking-wide text-stone-500">Visual asset not supplied</span></div>'
            )

        return f'''
        <div className="relative overflow-hidden bg-zinc-950 {aspect} {border_cls} flex flex-col justify-between {"p-0" if style_name == "full_bleed" else "p-4"} group select-none {"h-full w-full" if style_name == "full_bleed" else ""} data-origin="synthetic_demo" data-media-slot="{slot}">
          {image_markup}
          <div className="absolute inset-0 bg-gradient-to-t from-black/90 via-black/40 to-black/20 pointer-events-none" />
          <div className="flex items-center justify-between text-[11px] font-mono text-zinc-300 z-10">
            <span className="px-2 py-0.5 rounded bg-black/60 dark:bg-white/10 backdrop-blur-md border border-white/20 text-white font-bold"><bdi>{spec["role"].upper()}</bdi></span>
            <span className="inline-flex items-center gap-1.5 text-zinc-300 font-mono text-[10px] bg-black/50 px-2 py-0.5 rounded backdrop-blur-sm border border-white/10">
              <span className="w-1.5 h-1.5 rounded-full bg-emerald-400 animate-pulse"></span>
              <bdi>SYNTHETIC MEDIA SLOT — AWAITING SOURCE ASSET</bdi>
            </span>
          </div>
          <div className="z-10 -mx-4 -mb-4 p-4 text-white">
            <p className="text-xs font-semibold text-white/95 leading-snug drop-shadow-sm"><bdi>{safe_caption}</bdi></p>
          </div>
        </div>'''
