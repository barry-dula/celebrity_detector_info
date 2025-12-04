# AutoSound AI
## Sound-Based Vehicle Diagnostic System

### Complete Technical Documentation
**Version 1.0 | November 2025**

---

# Table of Contents

1. [Executive Summary](#1-executive-summary)
2. [Product Requirements Document (PRD)](#2-product-requirements-document-prd)
3. [System Architecture](#3-system-architecture)
4. [API Schema](#4-api-schema)
5. [Data Models](#5-data-models)
6. [Use Cases](#6-use-cases)
7. [Technical Specifications](#7-technical-specifications)
8. [Appendices](#8-appendices)

---

# 1. Executive Summary

## 1.1 Vision Statement

**AutoSound AI** is a revolutionary mobile-first diagnostic platform that democratizes vehicle maintenance by enabling anyone—from everyday drivers to professional mechanics—to identify mechanical faults in any vehicle using just their smartphone's microphone. By leveraging advanced deep learning sound classification built with PyTorch, we transform the centuries-old practice of "listening to your car" into a precise, data-driven diagnostic tool.

## 1.2 Technology Stack

| Layer | Technology |
|-------|------------|
| **Mobile App** | Flutter 3.16+ (iOS & Android) |
| **Backend API** | FastAPI (Python 3.11+) |
| **ML Framework** | PyTorch 2.0+ |
| **Database** | PostgreSQL 15+ |
| **Cache** | Redis 7+ |
| **Message Queue** | RabbitMQ |
| **Storage** | AWS S3 / MinIO |
| **Search** | Elasticsearch 8+ |
| **Containerization** | Docker, Kubernetes |

## 1.3 Key Value Propositions

| Stakeholder | Value |
|-------------|-------|
| **Vehicle Owners** | Early fault detection, avoid overcharging, peace of mind |
| **Mechanics** | Faster diagnosis, better customer communication |
| **Fleet Managers** | Predictive maintenance, reduced downtime |
| **Used Car Buyers** | Pre-purchase inspection confidence |

## 1.4 Success Metrics

| Metric | Target (Year 1) |
|--------|-----------------|
| Monthly Active Users | 500,000 |
| Diagnostic Accuracy | >90% |
| App Store Rating | >4.5 stars |
| Paid Conversion Rate | 5% |
| Customer Retention (30-day) | >40% |

---

# 2. Product Requirements Document (PRD)

## 2.1 Problem Statement

### Current Pain Points

**For Vehicle Owners:**
- 73% of drivers cannot identify warning sounds, leading to delayed repairs
- Without knowledge, drivers pay an average of 34% more for unnecessary repairs
- Fear of sudden breakdowns causes stress and safety concerns
- Difficulty explaining sounds to mechanics across different languages

**For Mechanics & Repair Shops:**
- Significant time spent on initial diagnosis before actual repair
- Difficulty explaining technical issues to non-technical customers
- Unable to capture customers who don't know they need service

**For Fleet Managers:**
- Discovering issues only after breakdowns
- Average fleet downtime costs $448-760 per vehicle per day
- Driver-reported issues are unreliable and inconsistent

### Market Opportunity

- Global automotive diagnostic market: **$45.6B** (2024), projected **$78.2B** by 2030
- **1.4 billion** vehicles worldwide requiring regular maintenance
- **78%** smartphone penetration among vehicle owners

## 2.2 Target Users & Personas

### Persona 1: "Everyday Emma" - Regular Vehicle Owner

| Attribute | Description |
|-----------|-------------|
| **Age** | 28-55 |
| **Technical Level** | Low to Medium |
| **Vehicle** | Personal car, 3-8 years old |
| **Pain Points** | Doesn't understand car sounds, fears being overcharged |
| **Goals** | Peace of mind, avoid breakdowns, fair repair prices |
| **Usage Pattern** | Monthly checks, immediate use when hearing unusual sounds |

### Persona 2: "Mechanic Mike" - Professional Technician

| Attribute | Description |
|-----------|-------------|
| **Age** | 25-50 |
| **Technical Level** | Expert |
| **Vehicle** | Works on multiple vehicles daily |
| **Pain Points** | Time-consuming initial diagnosis, customer communication |
| **Goals** | Faster diagnosis, better customer trust, increased efficiency |
| **Usage Pattern** | Daily, multiple times per vehicle |

### Persona 3: "Fleet Manager Frank" - Commercial Fleet Operator

| Attribute | Description |
|-----------|-------------|
| **Age** | 35-55 |
| **Technical Level** | Medium |
| **Fleet Size** | 20-500 vehicles |
| **Pain Points** | Unexpected breakdowns, maintenance scheduling, compliance |
| **Goals** | Reduce downtime, predictive maintenance, cost control |
| **Usage Pattern** | Continuous monitoring, weekly reviews |

### Persona 4: "DIY Dave" - Car Enthusiast

| Attribute | Description |
|-----------|-------------|
| **Age** | 20-45 |
| **Technical Level** | Medium to High |
| **Vehicle** | Project cars, performance vehicles |
| **Pain Points** | Wants detailed technical information for self-repair |
| **Goals** | Accurate diagnosis, learn about car mechanics |
| **Usage Pattern** | Weekly during projects, immediate when issues arise |

### Secondary Personas
- **Used Car Buyer**: Pre-purchase inspection
- **Insurance Adjuster**: Claim verification
- **Roadside Assistance**: Remote pre-diagnosis
- **Driving Instructor**: Teaching vehicle awareness

## 2.3 Feature Requirements

### 2.3.1 MVP Features (Phase 1)

#### F-001: Audio Recording & Upload

| Attribute | Specification |
|-----------|---------------|
| **Priority** | P0 - Critical |
| **Recording Duration** | 5-60 seconds |
| **Audio Format** | WAV, MP3, M4A (converted to WAV for processing) |
| **Sample Rate** | 44.1kHz minimum, 48kHz recommended |
| **Noise Filtering** | Basic ambient noise reduction |
| **Offline Recording** | Yes, with queue for later upload |

#### F-002: Sound Classification Engine

| Attribute | Specification |
|-----------|---------------|
| **Priority** | P0 - Critical |
| **Model Architecture** | Audio Spectrogram Transformer (AST) |
| **Supported Faults** | 50+ fault types |
| **Confidence Threshold** | Display results >70% confidence |
| **Response Time** | <5 seconds for standard analysis |
| **Accuracy Target** | >85% on supported fault types |

**Supported Fault Categories:**

| Category | Fault Types |
|----------|-------------|
| **Engine** | Knocking, Misfire, Timing belt issues, Valve train noise, Rod bearing failure, Piston slap, Detonation/ping |
| **Exhaust** | Exhaust leak, Catalytic converter rattle, Muffler damage, Manifold leak |
| **Brakes** | Brake pad wear, Rotor damage, Caliper sticking, ABS pump noise, Brake drum scrape |
| **Suspension** | Strut mount wear, Ball joint noise, Sway bar link, Shock absorber failure, Control arm bushing |
| **Transmission** | Gear grinding, Clutch slip, Torque converter shudder, Synchro wear |
| **Belts & Pulleys** | Serpentine belt squeal, Tensioner bearing, Idler pulley, AC compressor |
| **Steering** | Power steering pump whine, Rack and pinion, Tie rod end |
| **Wheel/Bearing** | Wheel bearing failure, CV joint click, Hub assembly noise |

#### F-003: Diagnostic Results Display

| Attribute | Specification |
|-----------|---------------|
| **Priority** | P0 - Critical |
| **Information Shown** | Fault type, confidence %, severity level, description |
| **Severity Levels** | Critical, High, Medium, Low, Informational |
| **Visual Indicators** | Color-coded severity, animated indicators |
| **Multi-Language** | English, Spanish, Portuguese, French, German, Chinese |

#### F-004: User Account Management

| Attribute | Specification |
|-----------|---------------|
| **Priority** | P0 - Critical |
| **Auth Methods** | Email/Password, Google, Apple Sign-In |
| **Profile Data** | Name, email, phone, location |
| **Data Export** | GDPR-compliant data export |

#### F-005: Vehicle Profile Management

| Attribute | Specification |
|-----------|---------------|
| **Priority** | P0 - Critical |
| **Vehicle Data** | Make, model, year, engine type, mileage, VIN (optional) |
| **Multi-Vehicle** | Up to 5 vehicles per free account |
| **VIN Decoding** | Automatic vehicle info from VIN |

#### F-006: Diagnostic History

| Attribute | Specification |
|-----------|---------------|
| **Priority** | P1 - High |
| **Storage** | Last 50 diagnostics (free), unlimited (premium) |
| **Comparison** | Side-by-side comparison of scans |
| **Trends** | Health score tracking over time |

#### F-007: Repair Recommendations

| Attribute | Specification |
|-----------|---------------|
| **Priority** | P1 - High |
| **Content** | Description, urgency, DIY possibility, estimated cost range |
| **Cost Estimates** | Regional pricing based on user location |
| **Urgency Guidance** | "Immediate", "Within week", "Soon", "Monitor" |

### 2.3.2 Enhanced Features (Phase 2)

| Feature | Description | Priority |
|---------|-------------|----------|
| **Real-Time Monitoring** | Continuous sound analysis while driving | P1 |
| **Repair Shop Marketplace** | Find, book, and review local shops | P1 |
| **Detailed Repair Guides** | Step-by-step DIY instructions with videos | P2 |
| **Parts Pricing & Ordering** | Integration with auto parts retailers | P2 |
| **AR Diagnostic Assistant** | Camera overlay showing component locations | P2 |
| **OBD-II Integration** | Combine audio with OBD diagnostic codes | P2 |
| **Voice Assistant** | Google Assistant, Siri, Alexa integration | P3 |

### 2.3.3 Premium/Enterprise Features (Phase 3)

| Feature | Description | Priority |
|---------|-------------|----------|
| **Fleet Management Dashboard** | Multi-vehicle monitoring, analytics | P1 (Enterprise) |
| **White-Label Solution** | Customizable for dealerships, insurance | P2 (Enterprise) |
| **Predictive Maintenance AI** | Failure prediction from trend analysis | P1 |
| **Expert Mechanic Network** | Live consultation with certified mechanics | P2 |
| **Insurance Integration** | Certified reports for claims | P3 |

## 2.4 Non-Functional Requirements

### Performance Requirements

| Metric | Requirement |
|--------|-------------|
| API Response Time | <500ms for 95th percentile |
| Audio Analysis Time | <5 seconds for 30-second clip |
| App Launch Time | <3 seconds cold start |
| Concurrent Users | Support 100,000+ simultaneous |
| Upload Speed | Handle files up to 50MB |

### Reliability Requirements

| Metric | Requirement |
|--------|-------------|
| Uptime | 99.9% availability |
| Data Durability | 99.999999999% (11 nines) |
| Recovery Time Objective | <4 hours |
| Recovery Point Objective | <1 hour |

### Security Requirements

| Requirement | Implementation |
|-------------|----------------|
| Data Encryption | AES-256 at rest, TLS 1.3 in transit |
| Authentication | JWT with refresh tokens, optional MFA |
| Authorization | Role-based access control (RBAC) |
| API Security | Rate limiting, API keys for partners |
| Compliance | GDPR, CCPA, SOC 2 Type II |

## 2.5 Business Model

### Consumer Tiers

| Tier | Price | Features |
|------|-------|----------|
| **Free** | $0 | 5 scans/month, basic diagnostics, 1 vehicle |
| **Plus** | $4.99/month | 50 scans/month, full diagnostics, 3 vehicles, history |
| **Pro** | $9.99/month | Unlimited scans, real-time monitoring, 10 vehicles, priority support |

### Business Tiers

| Tier | Price | Features |
|------|-------|----------|
| **Shop Basic** | $49/month | 100 scans, 2 users, customer reports |
| **Shop Pro** | $149/month | 500 scans, 10 users, API access, branding |
| **Enterprise** | Custom | Unlimited, full API, dedicated support, SLA |

### Additional Revenue Streams
- Repair shop lead generation (per referral fee)
- Parts affiliate commissions (5-8%)
- Expert consultation fees (30% platform fee)
- Insurance integrations (per-verification fee)
- White-label licensing

---

# 3. System Architecture

## 3.1 High-Level System Overview

```
┌─────────────────────────────────────────────────────────────────────────────────┐
│                              AUTOSOUND AI ARCHITECTURE                          │
├─────────────────────────────────────────────────────────────────────────────────┤
│                                                                                 │
│  ┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐             │
│  │   Flutter App   │    │   Flutter App   │    │   Web Dashboard │             │
│  │   (iOS/Android) │    │   (iOS/Android) │    │   (React)       │             │
│  │   Consumer      │    │   Professional  │    │   Fleet/Admin   │             │
│  └────────┬────────┘    └────────┬────────┘    └────────┬────────┘             │
│           │                      │                      │                       │
│           └──────────────────────┼──────────────────────┘                       │
│                                  │                                              │
│                          ┌───────▼───────┐                                      │
│                          │   API Gateway │                                      │
│                          │   (Kong/AWS)  │                                      │
│                          └───────┬───────┘                                      │
│                                  │                                              │
│           ┌──────────────────────┼──────────────────────┐                       │
│           │                      │                      │                       │
│    ┌──────▼──────┐       ┌──────▼──────┐       ┌──────▼──────┐                 │
│    │   FastAPI   │       │   FastAPI   │       │   FastAPI   │                 │
│    │   Auth      │       │   Core      │       │   ML        │                 │
│    │   Service   │       │   Service   │       │   Service   │                 │
│    └──────┬──────┘       └──────┬──────┘       └──────┬──────┘                 │
│           │                      │                      │                       │
│    ┌──────▼──────────────────────▼──────────────────────▼──────┐               │
│    │                    Message Queue (RabbitMQ)               │               │
│    └──────┬──────────────────────┬──────────────────────┬──────┘               │
│           │                      │                      │                       │
│    ┌──────▼──────┐       ┌──────▼──────┐       ┌──────▼──────┐                 │
│    │ mongoDB  │       │    Redis    │       │  PyTorch    │                 │
│    │  Database   │       │    Cache    │       │  Inference  │                 │
│    └─────────────┘       └─────────────┘       └─────────────┘                 │
│                                                                                 │
│    ┌─────────────┐       ┌─────────────┐       ┌─────────────┐                 │
│    │     S3      │       │Elasticsearch│       │   MinIO     │                 │
│    │   Storage   │       │   Search    │       │   Audio     │                 │
│    └─────────────┘       └─────────────┘       └─────────────┘                 │
│                                                                                 │
└─────────────────────────────────────────────────────────────────────────────────┘
```

## 3.2 Detailed Component Architecture

### 3.2.1 Flutter Mobile Application Architecture

```
┌─────────────────────────────────────────────────────────────────────────────────┐
│                            FLUTTER MOBILE APPLICATION                           │
├─────────────────────────────────────────────────────────────────────────────────┤
│                                                                                 │
│  ┌──────────────────────────────────────────────────────────────────────────┐  │
│  │                         PRESENTATION LAYER                                │  │
│  │  ┌─────────────┐ ┌─────────────┐ ┌─────────────┐ ┌─────────────┐        │  │
│  │  │   Home      │ │  Recording  │ │   Results   │ │   Profile   │        │  │
│  │  │   Screen    │ │   Screen    │ │   Screen    │ │   Screen    │        │  │
│  │  └─────────────┘ └─────────────┘ └─────────────┘ └─────────────┘        │  │
│  │  ┌─────────────┐ ┌─────────────┐ ┌─────────────┐ ┌─────────────┐        │  │
│  │  │   History   │ │   Vehicle   │ │   Shop      │ │   Settings  │        │  │
│  │  │   Screen    │ │   Manager   │ │   Finder    │ │   Screen    │        │  │
│  │  └─────────────┘ └─────────────┘ └─────────────┘ └─────────────┘        │  │
│  └──────────────────────────────────────────────────────────────────────────┘  │
│                                                                                 │
│  ┌──────────────────────────────────────────────────────────────────────────┐  │
│  │                         STATE MANAGEMENT (Riverpod)                       │  │
│  │  ┌─────────────┐ ┌─────────────┐ ┌─────────────┐ ┌─────────────┐        │  │
│  │  │   Auth      │ │  Diagnostic │ │   Vehicle   │ │   Audio     │        │  │
│  │  │   Provider  │ │   Provider  │ │   Provider  │ │   Provider  │        │  │
│  │  └─────────────┘ └─────────────┘ └─────────────┘ └─────────────┘        │  │
│  └──────────────────────────────────────────────────────────────────────────┘  │
│                                                                                 │
│  ┌──────────────────────────────────────────────────────────────────────────┐  │
│  │                           SERVICE LAYER                                   │  │
│  │  ┌─────────────┐ ┌─────────────┐ ┌─────────────┐ ┌─────────────┐        │  │
│  │  │   API       │ │   Audio     │ │   Storage   │ │   Analytics │        │  │
│  │  │   Service   │ │   Service   │ │   Service   │ │   Service   │        │  │
│  │  └─────────────┘ └─────────────┘ └─────────────┘ └─────────────┘        │  │
│  └──────────────────────────────────────────────────────────────────────────┘  │
│                                                                                 │
│  ┌──────────────────────────────────────────────────────────────────────────┐  │
│  │                            DATA LAYER                                     │  │
│  │  ┌─────────────┐ ┌─────────────┐ ┌─────────────┐ ┌─────────────┐        │  │
│  │  │   Hive      │ │   SQLite    │ │   Shared    │ │   Secure    │        │  │
│  │  │   Cache     │ │   Local DB  │ │   Prefs     │ │   Storage   │        │  │
│  │  └─────────────┘ └─────────────┘ └─────────────┘ └─────────────┘        │  │
│  └──────────────────────────────────────────────────────────────────────────┘  │
│                                                                                 │
│  ┌──────────────────────────────────────────────────────────────────────────┐  │
│  │                        NATIVE INTEGRATIONS                                │  │
│  │  ┌─────────────┐ ┌─────────────┐ ┌─────────────┐ ┌─────────────┐        │  │
│  │  │ Microphone  │ │   Camera    │ │   GPS       │ │   Push      │        │  │
│  │  │   Access    │ │   (AR)      │ │   Location  │ │   Notifs    │        │  │
│  │  └─────────────┘ └─────────────┘ └─────────────┘ └─────────────┘        │  │
│  │  ┌─────────────┐ ┌─────────────┐ ┌─────────────┐                        │  │
│  │  │  Bluetooth  │ │   TFLite    │ │   CoreML    │                        │  │
│  │  │   (OBD-II)  │ │   (Android) │ │   (iOS)     │                        │  │
│  │  └─────────────┘ └─────────────┘ └─────────────┘                        │  │
│  └──────────────────────────────────────────────────────────────────────────┘  │
│                                                                                 │
└─────────────────────────────────────────────────────────────────────────────────┘
```

### 3.2.2 FastAPI Backend Services Architecture

```
┌─────────────────────────────────────────────────────────────────────────────────┐
│                          FASTAPI BACKEND SERVICES                               │
├─────────────────────────────────────────────────────────────────────────────────┤
│                                                                                 │
│  ┌─────────────────────────────────────────────────────────────────────────┐   │
│  │                         API GATEWAY (Kong/AWS ALB)                       │   │
│  │  • Rate Limiting  • Load Balancing  • SSL Termination  • Auth Proxy     │   │
│  └─────────────────────────────────────────────────────────────────────────┘   │
│                                      │                                          │
│       ┌──────────────────────────────┼──────────────────────────────┐          │
│       │                              │                              │          │
│  ┌────▼────┐  ┌────────────┐  ┌─────▼─────┐  ┌────────────┐  ┌────▼────┐      │
│  │  AUTH   │  │  VEHICLE   │  │   DIAG    │  │   SHOP     │  │  FLEET  │      │
│  │ SERVICE │  │  SERVICE   │  │  SERVICE  │  │  SERVICE   │  │ SERVICE │      │
│  ├─────────┤  ├────────────┤  ├───────────┤  ├────────────┤  ├─────────┤      │
│  │Register │  │Add Vehicle │  │Upload     │  │Search Shops│  │Dashboard│      │
│  │Login    │  │Update Info │  │Analyze    │  │Get Details │  │Alerts   │      │
│  │OAuth    │  │Get History │  │Get Results│  │Book Appt   │  │Reports  │      │
│  │Refresh  │  │VIN Decode  │  │Compare    │  │Reviews     │  │Vehicles │      │
│  │Profile  │  │Statistics  │  │History    │  │Quotes      │  │Drivers  │      │
│  └────┬────┘  └─────┬──────┘  └─────┬─────┘  └─────┬──────┘  └────┬────┘      │
│       │             │               │              │              │            │
│  ┌────▼─────────────▼───────────────▼──────────────▼──────────────▼────┐       │
│  │                        MESSAGE BROKER (RabbitMQ)                     │       │
│  │  Queues: audio_processing, notifications, analytics, ml_training    │       │
│  └─────────────────────────────────┬───────────────────────────────────┘       │
│                                    │                                            │
│       ┌────────────────────────────┼────────────────────────────┐              │
│       │                            │                            │              │
│  ┌────▼────┐              ┌───────▼───────┐              ┌─────▼─────┐         │
│  │  AUDIO  │              │      ML       │              │   NOTIF   │         │
│  │ WORKER  │              │   INFERENCE   │              │  WORKER   │         │
│  ├─────────┤              │    SERVICE    │              ├───────────┤         │
│  │Preprocess│             ├───────────────┤              │Push Notif │         │
│  │Validate │              │Load Models    │              │Email      │         │
│  │Convert  │              │Batch Inference│              │SMS        │         │
│  │Store    │              │Real-time      │              │In-App     │         │
│  └─────────┘              │Model Serving  │              └───────────┘         │
│                           └───────────────┘                                     │
│                                                                                 │
└─────────────────────────────────────────────────────────────────────────────────┘
```

### 3.2.3 ML Pipeline Architecture

```
┌─────────────────────────────────────────────────────────────────────────────────┐
│                          ML/AI PIPELINE ARCHITECTURE                            │
├─────────────────────────────────────────────────────────────────────────────────┤
│                                                                                 │
│  ┌───────────────────────────────────────────────────────────────────────────┐ │
│  │                         DATA COLLECTION PIPELINE                          │ │
│  │                                                                           │ │
│  │  ┌─────────────┐    ┌─────────────┐    ┌─────────────┐    ┌───────────┐  │ │
│  │  │ User Audio  │───▶│   Audio     │───▶│   Quality   │───▶│  Labeled  │  │ │
│  │  │  Uploads    │    │ Validation  │    │   Filter    │    │  Dataset  │  │ │
│  │  └─────────────┘    └─────────────┘    └─────────────┘    └───────────┘  │ │
│  └───────────────────────────────────────────────────────────────────────────┘ │
│                                                                                 │
│  ┌───────────────────────────────────────────────────────────────────────────┐ │
│  │                         TRAINING PIPELINE                                 │ │
│  │                                                                           │ │
│  │  ┌─────────────┐    ┌─────────────┐    ┌─────────────┐    ┌───────────┐  │ │
│  │  │   Audio     │───▶│ Spectrogram │───▶│   Model     │───▶│   Model   │  │ │
│  │  │Preprocessing│    │  Generation │    │  Training   │    │Evaluation │  │ │
│  │  └─────────────┘    └─────────────┘    └─────────────┘    └───────────┘  │ │
│  │                                                                           │ │
│  │  Processing Steps:                                                        │ │
│  │  • Noise Removal          • Mel-Spectrogram      • PyTorch Lightning     │ │
│  │  • Normalization          • MFCC Extraction      • Distributed Training  │ │
│  │  • Augmentation           • Chromagram           • Mixed Precision       │ │
│  │  • Segmentation           • Spectral Features    • Hyperparameter Tuning │ │
│  └───────────────────────────────────────────────────────────────────────────┘ │
│                                                                                 │
│  ┌───────────────────────────────────────────────────────────────────────────┐ │
│  │                    AUDIO SPECTROGRAM TRANSFORMER (AST)                    │ │
│  │                                                                           │ │
│  │   ┌──────────┐    ┌──────────┐    ┌──────────┐    ┌──────────┐          │ │
│  │   │  Input   │    │  Patch   │    │Transformer│   │  Class   │          │ │
│  │   │  Audio   │───▶│ Embedding│───▶│  Encoder │───▶│  Output  │          │ │
│  │   │          │    │  (16x16) │    │(12 layers)│   │ (50+)    │          │ │
│  │   └──────────┘    └──────────┘    └──────────┘    └──────────┘          │ │
│  │                                                                           │ │
│  │   [Mel-Spectrogram 128x1024] → [Patches] → [Attention] → [Softmax]       │ │
│  └───────────────────────────────────────────────────────────────────────────┘ │
│                                                                                 │
│  ┌───────────────────────────────────────────────────────────────────────────┐ │
│  │                         INFERENCE PIPELINE                                │ │
│  │                                                                           │ │
│  │  ┌─────────────┐    ┌─────────────┐    ┌─────────────┐    ┌───────────┐  │ │
│  │  │  Incoming   │───▶│  Preprocess │───▶│    Model    │───▶│   Post    │  │ │
│  │  │   Audio     │    │   + Cache   │    │  Inference  │    │  Process  │  │ │
│  │  └─────────────┘    └─────────────┘    └─────────────┘    └───────────┘  │ │
│  │                                                                           │ │
│  │  Serving Options:                                                         │ │
│  │  ┌─────────────┐    ┌─────────────┐    ┌─────────────┐                   │ │
│  │  │ TorchServe  │    │ ONNX Runtime│    │  TF Lite    │                   │ │
│  │  │  (Cloud)    │    │  (Cloud)    │    │  (Edge)     │                   │ │
│  │  └─────────────┘    └─────────────┘    └─────────────┘                   │ │
│  └───────────────────────────────────────────────────────────────────────────┘ │
│                                                                                 │
└─────────────────────────────────────────────────────────────────────────────────┘
```

## 3.3 Audio Processing Pipeline

```
┌─────────────────────────────────────────────────────────────────────────────────┐
│                      AUDIO PROCESSING PIPELINE                                  │
├─────────────────────────────────────────────────────────────────────────────────┤
│                                                                                 │
│  INPUT                PREPROCESSING              FEATURE EXTRACTION             │
│    │                       │                           │                        │
│    ▼                       ▼                           ▼                        │
│  ┌───────┐           ┌───────────┐              ┌───────────────┐              │
│  │ Audio │           │  Resample │              │ Mel Spectrogram│              │
│  │ File  │──────────▶│  to 16kHz │─────────────▶│  (128 mels)    │             │
│  │(WAV)  │           │           │              │                │              │
│  └───────┘           └───────────┘              └───────┬───────┘              │
│                            │                            │                       │
│                            ▼                            │                       │
│                      ┌───────────┐                      │                       │
│                      │  Noise    │                      │                       │
│                      │ Reduction │                      │                       │
│                      │(Spectral) │                      │                       │
│                      └───────────┘                      │                       │
│                            │                            │                       │
│                            ▼                            ▼                       │
│                      ┌───────────┐              ┌───────────────┐              │
│                      │Normalize  │              │     MFCC      │              │
│                      │ -3dB Peak │              │ (40 coeffs)   │              │
│                      └───────────┘              └───────┬───────┘              │
│                            │                            │                       │
│                            ▼                            │                       │
│                      ┌───────────┐                      │                       │
│                      │  Segment  │                      │                       │
│                      │ to 4 sec  │                      │                       │
│                      │  windows  │                      │                       │
│                      └───────────┘                      │                       │
│                            │                            │                       │
│  MODEL INFERENCE           │                            │                       │
│    │                       ▼                            ▼                       │
│    │              ┌─────────────────────────────────────────┐                  │
│    │              │          FEATURE FUSION                 │                  │
│    │              │   [Mel-Spec | MFCC | Delta | Delta²]   │                  │
│    │              └─────────────────┬───────────────────────┘                  │
│    │                                │                                           │
│    ▼                                ▼                                           │
│  ┌─────────────────────────────────────────────────────────────────────────┐   │
│  │                  AUDIO SPECTROGRAM TRANSFORMER (AST)                     │   │
│  │                                                                          │   │
│  │  Input → Patch Embedding → Positional Encoding → Transformer → Output   │   │
│  │                                                                          │   │
│  └─────────────────────────────────────┬────────────────────────────────────┘   │
│                                        │                                        │
│  POST-PROCESSING                       ▼                                        │
│                               ┌───────────────┐                                 │
│                               │   Softmax     │                                 │
│                               │  (50+ classes)│                                 │
│                               └───────┬───────┘                                 │
│                                       │                                         │
│  ┌───────────────┐           ┌───────▼───────┐           ┌───────────────┐     │
│  │  Confidence   │           │   Severity    │           │   Generate    │     │
│  │  Thresholding │──────────▶│  Assessment   │──────────▶│   Response    │     │
│  │   (>0.70)     │           │    Model      │           │    JSON       │     │
│  └───────────────┘           └───────────────┘           └───────────────┘     │
│                                                                                 │
│  OUTPUT EXAMPLE:                                                                │
│  {                                                                              │
│    "fault_type": "engine_knock",                                               │
│    "confidence": 0.87,                                                          │
│    "severity": "high",                                                          │
│    "recommendations": [...],                                                    │
│    "estimated_cost": {"min": 500, "max": 1500}                                 │
│  }                                                                              │
│                                                                                 │
└─────────────────────────────────────────────────────────────────────────────────┘
```

## 3.4 Data Flow Diagram

```
┌─────────────────────────────────────────────────────────────────────────────────┐
│                         AUDIO DIAGNOSTIC DATA FLOW                              │
├─────────────────────────────────────────────────────────────────────────────────┤
│                                                                                 │
│  USER                    MOBILE APP                BACKEND                      │
│    │                         │                        │                         │
│    │  1. Start Recording     │                        │                         │
│    │────────────────────────▶│                        │                         │
│    │                         │                        │                         │
│    │                    ┌────┴────┐                   │                         │
│    │                    │ Record  │                   │                         │
│    │                    │ 10-30s  │                   │                         │
│    │                    │ Audio   │                   │                         │
│    │                    └────┬────┘                   │                         │
│    │                         │                        │                         │
│    │  2. Recording Complete  │                        │                         │
│    │◀────────────────────────│                        │                         │
│    │                         │                        │                         │
│    │                    ┌────┴────┐                   │                         │
│    │                    │ Local   │                   │                         │
│    │                    │Preproc. │                   │                         │
│    │                    │(denoise)│                   │                         │
│    │                    └────┬────┘                   │                         │
│    │                         │                        │                         │
│    │                         │  3. Upload Audio       │                         │
│    │                         │───────────────────────▶│                         │
│    │                         │     POST /diagnostics  │                         │
│    │                         │                   ┌────┴────┐                    │
│    │                         │                   │Validate │                    │
│    │                         │                   │& Store  │                    │
│    │                         │                   └────┬────┘                    │
│    │                         │                        │                         │
│    │                         │                   ┌────┴────┐                    │
│    │                         │                   │ Queue   │                    │
│    │                         │                   │Processing                    │
│    │                         │                   └────┬────┘                    │
│    │                         │                        │                         │
│    │                         │  4. Job ID             │                         │
│    │                         │◀───────────────────────│                         │
│    │                         │                        │                         │
│    │  5. Processing...       │                        │    ML INFERENCE         │
│    │◀────────────────────────│                        │         │               │
│    │     (WebSocket)         │                   ┌────┴────┐    │               │
│    │                         │                   │ Convert │    │               │
│    │                         │                   │to Spec. │    │               │
│    │                         │                   └────┬────┘    │               │
│    │                         │                        │         │               │
│    │                         │                   ┌────┴────┐    │               │
│    │                         │                   │  AST    │◀───┘               │
│    │                         │                   │  Model  │                    │
│    │                         │                   └────┬────┘                    │
│    │                         │                        │                         │
│    │                         │                   ┌────┴────┐                    │
│    │                         │                   │ Post    │                    │
│    │                         │                   │Process  │                    │
│    │                         │                   │Results  │                    │
│    │                         │                   └────┬────┘                    │
│    │                         │                        │                         │
│    │                         │  6. Results            │                         │
│    │                         │◀───────────────────────│                         │
│    │                         │    (WebSocket)         │                         │
│    │                    ┌────┴────┐                   │                         │
│    │                    │ Display │                   │                         │
│    │  7. View Results   │ Results │                   │                         │
│    │◀───────────────────│& Actions│                   │                         │
│    │                    └─────────┘                   │                         │
│                                                                                 │
└─────────────────────────────────────────────────────────────────────────────────┘
```

## 3.5 Database Schema

```
┌─────────────────────────────────────────────────────────────────────────────────┐
│                         DATABASE ENTITY RELATIONSHIPS                           │
├─────────────────────────────────────────────────────────────────────────────────┤
│                                                                                 │
│  ┌─────────────────┐         ┌─────────────────┐         ┌─────────────────┐   │
│  │     USERS       │         │    VEHICLES     │         │   DIAGNOSTICS   │   │
│  ├─────────────────┤         ├─────────────────┤         ├─────────────────┤   │
│  │ id (PK)         │◀───┐    │ id (PK)         │◀───┐    │ id (PK)         │   │
│  │ email           │    │    │ user_id (FK)    │────┘    │ vehicle_id (FK) │───│
│  │ password_hash   │    │    │ make            │         │ user_id (FK)    │───│
│  │ name            │    │    │ model           │         │ audio_file_url  │   │
│  │ phone           │    │    │ year            │         │ status          │   │
│  │ avatar_url      │    │    │ engine_type     │         │ created_at      │   │
│  │ subscription    │    │    │ vin             │         │ completed_at    │   │
│  │ created_at      │    │    │ mileage         │         │ duration_sec    │   │
│  │ updated_at      │    │    │ nickname        │         │ recording_type  │   │
│  │ last_login      │    │    │ photo_url       │         │ device_info     │   │
│  │ preferences     │    │    │ created_at      │         │ location        │   │
│  └────────┬────────┘    │    └─────────────────┘         └────────┬────────┘   │
│           │             │                                         │             │
│           │             └─────────────────────────────────────────│             │
│           │                                                       ▼             │
│  ┌────────▼────────┐                                    ┌─────────────────┐    │
│  │  USER_SETTINGS  │                                    │ DIAG_RESULTS    │    │
│  ├─────────────────┤                                    ├─────────────────┤    │
│  │ id (PK)         │                                    │ id (PK)         │    │
│  │ user_id (FK)    │                                    │ diagnostic_id   │────│
│  │ notifications   │                                    │ fault_type      │    │
│  │ language        │                                    │ confidence      │    │
│  │ units           │                                    │ severity        │    │
│  │ theme           │                                    │ description     │    │
│  └─────────────────┘                                    │ recommendation  │    │
│                                                         │ estimated_cost  │    │
│                                                         │ urgency         │    │
│  ┌─────────────────┐         ┌─────────────────┐        └─────────────────┘    │
│  │   REPAIR_SHOPS  │         │  APPOINTMENTS   │                                │
│  ├─────────────────┤         ├─────────────────┤                                │
│  │ id (PK)         │◀───┐    │ id (PK)         │                                │
│  │ name            │    │    │ user_id (FK)    │                                │
│  │ address         │    │    │ shop_id (FK)    │────────────────────────────────│
│  │ location        │    │    │ vehicle_id (FK) │                                │
│  │ phone           │    │    │ diagnostic_id   │                                │
│  │ rating          │    │    │ scheduled_at    │                                │
│  │ specialties     │    │    │ status          │                                │
│  │ hours           │    │    │ notes           │                                │
│  │ verified        │    └────│ created_at      │                                │
│  │ logo_url        │         └─────────────────┘                                │
│  └─────────────────┘                                                            │
│                                                                                 │
│  ┌─────────────────┐         ┌─────────────────┐         ┌─────────────────┐   │
│  │    FLEETS       │         │ FLEET_VEHICLES  │         │  FLEET_ALERTS   │   │
│  ├─────────────────┤         ├─────────────────┤         ├─────────────────┤   │
│  │ id (PK)         │◀───┐    │ id (PK)         │         │ id (PK)         │   │
│  │ owner_id (FK)   │    │    │ fleet_id (FK)   │─────────│ fleet_id (FK)   │───│
│  │ name            │    │    │ vehicle_id (FK) │         │ vehicle_id (FK) │   │
│  │ company         │    │    │ driver_id (FK)  │         │ diagnostic_id   │   │
│  │ plan            │    └────│ assigned_at     │         │ severity        │   │
│  │ created_at      │         │ status          │         │ acknowledged    │   │
│  └─────────────────┘         └─────────────────┘         │ created_at      │   │
│                                                          └─────────────────┘   │
│                                                                                 │
└─────────────────────────────────────────────────────────────────────────────────┘
```

## 3.6 Infrastructure Architecture

```
┌─────────────────────────────────────────────────────────────────────────────────┐
│                         AWS CLOUD INFRASTRUCTURE                                │
├─────────────────────────────────────────────────────────────────────────────────┤
│                                                                                 │
│  ┌─────────────────────────────────────────────────────────────────────────┐   │
│  │                              REGION: US-EAST-1                           │   │
│  │                                                                          │   │
│  │   ┌────────────────────────────────────────────────────────────────┐    │   │
│  │   │                        VPC (10.0.0.0/16)                        │    │   │
│  │   │                                                                 │    │   │
│  │   │  ┌──────────────────────────────────────────────────────────┐  │    │   │
│  │   │  │              PUBLIC SUBNETS (10.0.1.0/24)                 │  │    │   │
│  │   │  │  ┌─────────────┐    ┌─────────────┐    ┌─────────────┐  │  │    │   │
│  │   │  │  │     ALB     │    │    NAT      │    │  Bastion    │  │  │    │   │
│  │   │  │  │  (Gateway)  │    │   Gateway   │    │    Host     │  │  │    │   │
│  │   │  │  └──────┬──────┘    └─────────────┘    └─────────────┘  │  │    │   │
│  │   │  └─────────┼────────────────────────────────────────────────┘  │    │   │
│  │   │            │                                                    │    │   │
│  │   │  ┌─────────┼────────────────────────────────────────────────┐  │    │   │
│  │   │  │         │    PRIVATE SUBNETS (10.0.2.0/24)               │  │    │   │
│  │   │  │         ▼                                                │  │    │   │
│  │   │  │  ┌─────────────────────────────────────────────────┐    │  │    │   │
│  │   │  │  │              EKS KUBERNETES CLUSTER              │    │  │    │   │
│  │   │  │  │  ┌──────────┐ ┌──────────┐ ┌──────────┐        │    │  │    │   │
│  │   │  │  │  │ Auth     │ │ Core     │ │ ML       │        │    │  │    │   │
│  │   │  │  │  │ Service  │ │ Service  │ │ Service  │        │    │  │    │   │
│  │   │  │  │  │ (3 pods) │ │ (5 pods) │ │ (3 pods) │        │    │  │    │   │
│  │   │  │  │  └──────────┘ └──────────┘ └──────────┘        │    │  │    │   │
│  │   │  │  │                                                  │    │  │    │   │
│  │   │  │  │  ┌──────────┐ ┌──────────┐ ┌──────────┐        │    │  │    │   │
│  │   │  │  │  │ Audio    │ │ Notif    │ │ Shop     │        │    │  │    │   │
│  │   │  │  │  │ Worker   │ │ Worker   │ │ Service  │        │    │  │    │   │
│  │   │  │  │  │ (Auto)   │ │ (2 pods) │ │ (2 pods) │        │    │  │    │   │
│  │   │  │  │  └──────────┘ └──────────┘ └──────────┘        │    │  │    │   │
│  │   │  │  └──────────────────────────────────────────────────┘    │  │    │   │
│  │   │  │                                                          │  │    │   │
│  │   │  │  ┌──────────────────────────────────────────────────┐   │  │    │   │
│  │   │  │  │                  GPU INFERENCE                    │   │  │    │   │
│  │   │  │  │  ┌────────────┐  ┌────────────┐  ┌────────────┐  │   │  │    │   │
│  │   │  │  │  │ p3.2xlarge │  │ p3.2xlarge │  │ p3.2xlarge │  │   │  │    │   │
│  │   │  │  │  │ (V100 GPU) │  │ (V100 GPU) │  │ (V100 GPU) │  │   │  │    │   │
│  │   │  │  │  └────────────┘  └────────────┘  └────────────┘  │   │  │    │   │
│  │   │  │  └──────────────────────────────────────────────────┘   │  │    │   │
│  │   │  └──────────────────────────────────────────────────────────┘  │    │   │
│  │   │                                                                 │    │   │
│  │   │  ┌──────────────────────────────────────────────────────────┐  │    │   │
│  │   │  │              DATA SUBNETS (10.0.3.0/24)                   │  │    │   │
│  │   │  │  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────┐ │  │    │   │
│  │   │  │  │   RDS    │  │  Elasti  │  │  Amazon  │  │  Amazon  │ │  │    │   │
│  │   │  │  │ Postgres │  │  Cache   │  │    MQ    │  │    ES    │ │  │    │   │
│  │   │  │  │ (Multi-  │  │ (Redis)  │  │(RabbitMQ)│  │ (Search) │ │  │    │   │
│  │   │  │  │   AZ)    │  │          │  │          │  │          │ │  │    │   │
│  │   │  │  └──────────┘  └──────────┘  └──────────┘  └──────────┘ │  │    │   │
│  │   │  └──────────────────────────────────────────────────────────┘  │    │   │
│  │   └─────────────────────────────────────────────────────────────────┘    │   │
│  │                                                                          │   │
│  │  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐     │   │
│  │  │     S3      │  │ CloudFront  │  │    Route    │  │     SNS     │     │   │
│  │  │   Buckets   │  │     CDN     │  │     53      │  │    /SQS     │     │   │
│  │  └─────────────┘  └─────────────┘  └─────────────┘  └─────────────┘     │   │
│  └──────────────────────────────────────────────────────────────────────────┘   │
│                                                                                 │
└─────────────────────────────────────────────────────────────────────────────────┘
```

## 3.7 Security Architecture

```
┌─────────────────────────────────────────────────────────────────────────────────┐
│                          SECURITY ARCHITECTURE                                  │
├─────────────────────────────────────────────────────────────────────────────────┤
│                                                                                 │
│  ┌─────────────────────────────────────────────────────────────────────────┐   │
│  │                         APPLICATION SECURITY                             │   │
│  │                                                                          │   │
│  │  ┌─────────────┐    ┌─────────────┐    ┌─────────────┐                  │   │
│  │  │   OAuth     │    │    JWT      │    │    RBAC     │                  │   │
│  │  │   2.0       │    │   Tokens    │    │   Access    │                  │   │
│  │  │  (Social)   │    │  (15m/7d)   │    │  Control    │                  │   │
│  │  └─────────────┘    └─────────────┘    └─────────────┘                  │   │
│  │                                                                          │   │
│  │  ┌─────────────┐    ┌─────────────┐    ┌─────────────┐                  │   │
│  │  │   API Key   │    │    Rate     │    │   Input     │                  │   │
│  │  │   Auth      │    │  Limiting   │    │ Validation  │                  │   │
│  │  │ (Partners)  │    │ (100/min)   │    │ (Pydantic)  │                  │   │
│  │  └─────────────┘    └─────────────┘    └─────────────┘                  │   │
│  └─────────────────────────────────────────────────────────────────────────┘   │
│                                                                                 │
│  ┌─────────────────────────────────────────────────────────────────────────┐   │
│  │                         DATA SECURITY                                    │   │
│  │                                                                          │   │
│  │  ┌─────────────────────────────────────────────────────────────────┐    │   │
│  │  │                      ENCRYPTION                                  │    │   │
│  │  │   At Rest: AES-256          In Transit: TLS 1.3                 │    │   │
│  │  │   Key Management: AWS KMS   Certificates: ACM                   │    │   │
│  │  └─────────────────────────────────────────────────────────────────┘    │   │
│  │                                                                          │   │
│  │  ┌─────────────┐    ┌─────────────┐    ┌─────────────┐                  │   │
│  │  │   PII       │    │   Data      │    │   Backup    │                  │   │
│  │  │  Masking    │    │  Retention  │    │ Encryption  │                  │   │
│  │  └─────────────┘    └─────────────┘    └─────────────┘                  │   │
│  └─────────────────────────────────────────────────────────────────────────┘   │
│                                                                                 │
│  ┌─────────────────────────────────────────────────────────────────────────┐   │
│  │                         NETWORK SECURITY                                 │   │
│  │                                                                          │   │
│  │  ┌─────────────┐    ┌─────────────┐    ┌─────────────┐                  │   │
│  │  │    VPC      │    │   WAF       │    │   DDoS      │                  │   │
│  │  │  Isolation  │    │   Rules     │    │ Protection  │                  │   │
│  │  └─────────────┘    └─────────────┘    └─────────────┘                  │   │
│  │                                                                          │   │
│  │  ┌─────────────┐    ┌─────────────┐    ┌─────────────┐                  │   │
│  │  │  Security   │    │   Private   │    │   Network   │                  │   │
│  │  │   Groups    │    │  Subnets    │    │    ACLs     │                  │   │
│  │  └─────────────┘    └─────────────┘    └─────────────┘                  │   │
│  └─────────────────────────────────────────────────────────────────────────┘   │
│                                                                                 │
│  ┌─────────────────────────────────────────────────────────────────────────┐   │
│  │                         COMPLIANCE                                       │   │
│  │  ┌─────────────┐    ┌─────────────┐    ┌─────────────┐                  │   │
│  │  │    GDPR     │    │    CCPA     │    │   SOC 2     │                  │   │
│  │  │ Compliance  │    │ Compliance  │    │  Type II    │                  │   │
│  │  └─────────────┘    └─────────────┘    └─────────────┘                  │   │
│  │                                                                          │   │
│  │  Audit Logging: All API calls, data access, admin actions logged        │   │
│  │  Retention: 90 days hot, 2 years cold storage                           │   │
│  └─────────────────────────────────────────────────────────────────────────┘   │
│                                                                                 │
└─────────────────────────────────────────────────────────────────────────────────┘
```

---

# 4. API Schema

## 4.1 API Overview

### Base Information

| Attribute | Value |
|-----------|-------|
| **Base URL (Production)** | `https://api.autosound.ai/v1` |
| **Base URL (Staging)** | `https://staging-api.autosound.ai/v1` |
| **API Version** | v1.0 |
| **Protocol** | HTTPS (TLS 1.3) |
| **Format** | JSON |
| **Authentication** | Bearer Token (JWT) |

### Standard Response Format

**Success Response:**
```json
{
  "success": true,
  "data": { },
  "meta": {
    "request_id": "uuid",
    "timestamp": "ISO8601",
    "version": "1.0"
  },
  "errors": null
}
```

**Error Response:**
```json
{
  "success": false,
  "data": null,
  "meta": {
    "request_id": "uuid",
    "timestamp": "ISO8601"
  },
  "errors": [
    {
      "code": "ERROR_CODE",
      "message": "Human readable message",
      "field": "field_name",
      "details": {}
    }
  ]
}
```

### HTTP Status Codes

| Code | Description |
|------|-------------|
| 200 | Success |
| 201 | Created |
| 202 | Accepted (async processing) |
| 204 | No Content |
| 400 | Bad Request |
| 401 | Unauthorized |
| 403 | Forbidden |
| 404 | Not Found |
| 409 | Conflict |
| 422 | Validation Error |
| 429 | Rate Limited |
| 500 | Internal Server Error |
| 503 | Service Unavailable |

---

## 4.2 Authentication Endpoints

### 4.2.1 Register User

**POST** `/auth/register`

Creates a new user account.

**Request Body:**
```json
{
  "email": "user@example.com",
  "password": "SecureP@ss123",
  "name": "John Doe",
  "phone": "+1234567890",
  "accept_terms": true,
  "marketing_consent": false
}
```

**Validation Rules:**

| Field | Rules |
|-------|-------|
| email | Required, valid email format, unique |
| password | Required, min 8 chars, 1 uppercase, 1 number, 1 special character |
| name | Required, 2-100 characters |
| phone | Optional, E.164 format |
| accept_terms | Required, must be true |

**Response (201 Created):**
```json
{
  "success": true,
  "data": {
    "user": {
      "id": "usr_abc123def456",
      "email": "user@example.com",
      "name": "John Doe",
      "phone": "+1234567890",
      "avatar_url": null,
      "subscription": {
        "plan": "free",
        "status": "active",
        "scans_remaining": 5,
        "scans_reset_at": "2025-01-01T00:00:00Z"
      },
      "created_at": "2024-11-28T10:00:00Z"
    },
    "tokens": {
      "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
      "refresh_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
      "token_type": "Bearer",
      "expires_in": 900
    }
  }
}
```

---

### 4.2.2 Login

**POST** `/auth/login`

Authenticates user and returns tokens.

**Request Body:**
```json
{
  "email": "user@example.com",
  "password": "SecureP@ss123",
  "device_info": {
    "device_id": "device_xyz789",
    "device_type": "mobile",
    "os": "iOS",
    "os_version": "17.0",
    "app_version": "1.0.0"
  }
}
```

**Response (200 OK):**
```json
{
  "success": true,
  "data": {
    "user": {
      "id": "usr_abc123def456",
      "email": "user@example.com",
      "name": "John Doe",
      "avatar_url": "https://cdn.autosound.ai/avatars/abc.jpg",
      "subscription": {
        "plan": "plus",
        "status": "active",
        "scans_remaining": 47,
        "scans_reset_at": "2025-01-01T00:00:00Z"
      }
    },
    "tokens": {
      "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
      "refresh_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
      "token_type": "Bearer",
      "expires_in": 900
    }
  }
}
```

---

### 4.2.3 OAuth Login

**POST** `/auth/oauth/{provider}`

Authenticates via OAuth provider (google, apple).

**Path Parameters:**
- `provider`: `google` | `apple`

**Request Body:**
```json
{
  "id_token": "google_or_apple_id_token_here",
  "device_info": {
    "device_id": "device_xyz789",
    "device_type": "mobile"
  }
}
```

---

### 4.2.4 Refresh Token

**POST** `/auth/refresh`

Refreshes access token using refresh token.

**Request Body:**
```json
{
  "refresh_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."
}
```

**Response (200 OK):**
```json
{
  "success": true,
  "data": {
    "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
    "refresh_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
    "token_type": "Bearer",
    "expires_in": 900
  }
}
```

---

### 4.2.5 Logout

**POST** `/auth/logout`

Invalidates current session.

**Headers:**
```
Authorization: Bearer <access_token>
```

**Response (204 No Content)**

---

### 4.2.6 Password Reset Request

**POST** `/auth/password/reset-request`

Sends password reset email.

**Request Body:**
```json
{
  "email": "user@example.com"
}
```

**Response (200 OK):**
```json
{
  "success": true,
  "data": {
    "message": "Password reset email sent if account exists"
  }
}
```

---

### 4.2.7 Password Reset Confirm

**POST** `/auth/password/reset-confirm`

Resets password with token.

**Request Body:**
```json
{
  "token": "reset_token_from_email",
  "new_password": "NewSecureP@ss456"
}
```

---

## 4.3 User Profile Endpoints

### 4.3.1 Get Current User

**GET** `/users/me`

Returns current user profile.

**Headers:**
```
Authorization: Bearer <access_token>
```

**Response (200 OK):**
```json
{
  "success": true,
  "data": {
    "id": "usr_abc123def456",
    "email": "user@example.com",
    "name": "John Doe",
    "phone": "+1234567890",
    "avatar_url": "https://cdn.autosound.ai/avatars/abc.jpg",
    "subscription": {
      "plan": "plus",
      "status": "active",
      "scans_remaining": 47,
      "scans_reset_at": "2025-01-01T00:00:00Z",
      "features": {
        "max_vehicles": 3,
        "history_limit": 100,
        "real_time_monitoring": false,
        "priority_support": false
      }
    },
    "settings": {
      "language": "en",
      "units": "imperial",
      "notifications": {
        "push_enabled": true,
        "email_enabled": true,
        "diagnostic_alerts": true,
        "maintenance_reminders": true,
        "marketing": false
      },
      "theme": "system"
    },
    "statistics": {
      "total_diagnostics": 23,
      "vehicles_count": 2,
      "issues_detected": 5,
      "member_since": "2024-06-15T00:00:00Z"
    },
    "created_at": "2024-06-15T10:00:00Z",
    "updated_at": "2024-11-28T08:30:00Z"
  }
}
```

---

### 4.3.2 Update Profile

**PATCH** `/users/me`

Updates user profile information.

**Request Body:**
```json
{
  "name": "John Smith",
  "phone": "+1987654321",
  "settings": {
    "language": "es",
    "units": "metric",
    "notifications": {
      "marketing": true
    }
  }
}
```

---

### 4.3.3 Update Avatar

**POST** `/users/me/avatar`

Uploads new avatar image.

**Request:** `multipart/form-data`

| Field | Type | Description |
|-------|------|-------------|
| avatar | file | Image file (JPEG, PNG, max 5MB) |

---

### 4.3.4 Delete Account

**DELETE** `/users/me`

Permanently deletes user account and all associated data.

**Request Body:**
```json
{
  "password": "CurrentPassword123",
  "confirmation": "DELETE"
}
```

---

## 4.4 Vehicle Endpoints

### 4.4.1 List Vehicles

**GET** `/vehicles`

Returns user's vehicles.

**Query Parameters:**

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| limit | int | 20 | Results per page (max: 50) |
| offset | int | 0 | Pagination offset |
| sort | string | created_at | Sort field |
| order | string | desc | asc or desc |

**Response (200 OK):**
```json
{
  "success": true,
  "data": {
    "vehicles": [
      {
        "id": "veh_xyz789abc123",
        "nickname": "My Honda",
        "make": "Honda",
        "model": "Accord",
        "year": 2020,
        "engine_type": "2.0L I4 Turbo",
        "transmission": "automatic",
        "fuel_type": "gasoline",
        "vin": "1HGCV1F34LA123456",
        "mileage": 45000,
        "photo_url": "https://cdn.autosound.ai/vehicles/xyz.jpg",
        "health_score": 85,
        "last_diagnostic": {
          "id": "diag_abc123",
          "date": "2024-11-25T14:30:00Z",
          "status": "healthy",
          "issues_found": 1
        },
        "created_at": "2024-06-20T10:00:00Z",
        "updated_at": "2024-11-25T14:30:00Z"
      }
    ],
    "pagination": {
      "total": 2,
      "limit": 20,
      "offset": 0,
      "has_more": false
    }
  }
}
```

---

### 4.4.2 Create Vehicle

**POST** `/vehicles`

Adds a new vehicle to user's garage.

**Request Body:**
```json
{
  "nickname": "My Honda",
  "make": "Honda",
  "model": "Accord",
  "year": 2020,
  "engine_type": "2.0L I4 Turbo",
  "transmission": "automatic",
  "fuel_type": "gasoline",
  "vin": "1HGCV1F34LA123456",
  "mileage": 45000,
  "notes": "Purchased used in 2022"
}
```

**Response (201 Created):**
```json
{
  "success": true,
  "data": {
    "vehicle": {
      "id": "veh_xyz789abc123",
      "nickname": "My Honda",
      "make": "Honda",
      "model": "Accord",
      "year": 2020,
      "engine_type": "2.0L I4 Turbo",
      "transmission": "automatic",
      "fuel_type": "gasoline",
      "vin": "1HGCV1F34LA123456",
      "mileage": 45000,
      "photo_url": null,
      "health_score": null,
      "vin_decoded": {
        "manufacturer": "Honda",
        "plant_country": "USA",
        "vehicle_type": "Sedan",
        "body_class": "4-door"
      },
      "created_at": "2024-11-28T10:00:00Z"
    }
  }
}
```

---

### 4.4.3 Get Vehicle Details

**GET** `/vehicles/{vehicle_id}`

Returns detailed information for a single vehicle.

**Response (200 OK):**
```json
{
  "success": true,
  "data": {
    "vehicle": {
      "id": "veh_xyz789abc123",
      "nickname": "My Honda",
      "make": "Honda",
      "model": "Accord",
      "year": 2020,
      "engine_type": "2.0L I4 Turbo",
      "transmission": "automatic",
      "fuel_type": "gasoline",
      "vin": "1HGCV1F34LA123456",
      "mileage": 45000,
      "photo_url": "https://cdn.autosound.ai/vehicles/xyz.jpg",
      "health_score": 85,
      "health_trend": "stable",
      "maintenance_schedule": [
        {
          "service": "Oil Change",
          "due_mileage": 50000,
          "due_date": "2025-02-01",
          "status": "upcoming"
        },
        {
          "service": "Brake Inspection",
          "due_mileage": 60000,
          "due_date": "2025-06-01",
          "status": "scheduled"
        }
      ],
      "recent_diagnostics": [
        {
          "id": "diag_abc123",
          "date": "2024-11-25T14:30:00Z",
          "area": "engine",
          "status": "issues_found",
          "primary_fault": "valve_tick"
        }
      ],
      "statistics": {
        "total_diagnostics": 12,
        "issues_detected": 3,
        "issues_resolved": 2
      },
      "created_at": "2024-06-20T10:00:00Z",
      "updated_at": "2024-11-25T14:30:00Z"
    }
  }
}
```

---

### 4.4.4 Update Vehicle

**PATCH** `/vehicles/{vehicle_id}`

Updates vehicle information.

**Request Body:**
```json
{
  "nickname": "Honda Accord Sport",
  "mileage": 46500
}
```

---

### 4.4.5 Delete Vehicle

**DELETE** `/vehicles/{vehicle_id}`

Removes a vehicle from user's garage.

**Response (204 No Content)**

---

### 4.4.6 Decode VIN

**GET** `/vehicles/vin/decode`

Decodes VIN number to retrieve vehicle information.

**Query Parameters:**

| Parameter | Type | Description |
|-----------|------|-------------|
| vin | string | 17-character VIN |

**Response (200 OK):**
```json
{
  "success": true,
  "data": {
    "vin": "1HGCV1F34LA123456",
    "decoded": {
      "make": "Honda",
      "model": "Accord",
      "year": 2020,
      "engine": "2.0L I4 Turbo",
      "transmission": "CVT",
      "fuel_type": "Gasoline",
      "drive_type": "FWD",
      "body_class": "Sedan",
      "plant_country": "USA",
      "manufacturer": "Honda of America Mfg."
    }
  }
}
```

---

## 4.5 Diagnostic Endpoints

### 4.5.1 Create Diagnostic (Upload Audio)

**POST** `/diagnostics`

Uploads audio file and initiates diagnostic analysis.

**Request:** `multipart/form-data`

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| audio | file | Yes | Audio file (WAV, MP3, M4A, max 50MB) |
| vehicle_id | string | Yes | Vehicle UUID |
| recording_type | string | Yes | `quick_scan`, `full_scan`, `real_time`, `pre_purchase` |
| vehicle_area | string | Yes | `engine`, `brakes`, `suspension`, `exhaust`, `transmission`, `steering`, `general` |
| duration_seconds | float | Yes | Recording duration in seconds |
| device_info | json | No | Device metadata |
| location | json | No | GPS coordinates `{"latitude": 37.77, "longitude": -122.41}` |
| notes | string | No | User notes about the sound |

**Response (202 Accepted):**
```json
{
  "success": true,
  "data": {
    "diagnostic": {
      "id": "diag_new123abc456",
      "status": "processing",
      "vehicle_id": "veh_xyz789abc123",
      "recording_type": "quick_scan",
      "vehicle_area": "engine",
      "audio_url": "https://storage.autosound.ai/audio/diag_new123.wav",
      "duration_seconds": 15.5,
      "created_at": "2024-11-28T10:30:00Z",
      "estimated_completion": "2024-11-28T10:30:05Z"
    },
    "websocket_url": "wss://api.autosound.ai/ws/diagnostics/diag_new123abc456"
  }
}
```

---

### 4.5.2 Get Diagnostic Results

**GET** `/diagnostics/{diagnostic_id}`

Returns diagnostic status and results.

**Response (200 OK) - Completed:**
```json
{
  "success": true,
  "data": {
    "diagnostic": {
      "id": "diag_new123abc456",
      "status": "completed",
      "vehicle": {
        "id": "veh_xyz789abc123",
        "nickname": "My Honda",
        "make": "Honda",
        "model": "Accord",
        "year": 2020
      },
      "recording_type": "quick_scan",
      "vehicle_area": "engine",
      "audio_url": "https://storage.autosound.ai/audio/diag_new123.wav",
      "spectrogram_url": "https://storage.autosound.ai/spectrograms/diag_new123.png",
      "duration_seconds": 15.5,
      "location": {
        "latitude": 37.7749,
        "longitude": -122.4194,
        "address": "San Francisco, CA"
      },
      "results": {
        "overall_status": "issues_found",
        "health_score": 72,
        "faults": [
          {
            "id": "fault_001",
            "type": "valve_tick",
            "category": "engine",
            "subcategory": "valvetrain",
            "confidence": 0.87,
            "severity": "medium",
            "severity_score": 6,
            "description": "Rhythmic ticking sound detected from the engine's valve train area, consistent with valve lash issues or worn hydraulic lifters.",
            "technical_details": {
              "frequency_range": "800-1200 Hz",
              "pattern": "rhythmic",
              "correlation_rpm": true
            },
            "recommendation": {
              "action": "Schedule service within 2 weeks",
              "urgency": "soon",
              "diy_possible": false,
              "diy_difficulty": null,
              "professional_required": true,
              "estimated_cost": {
                "min": 150,
                "max": 400,
                "currency": "USD",
                "includes_parts": true,
                "includes_labor": true
              },
              "estimated_repair_time": "1-2 hours",
              "potential_consequences": [
                "Increased engine wear",
                "Reduced fuel efficiency",
                "Possible engine damage if ignored"
              ]
            },
            "related_faults": ["lifter_noise", "camshaft_wear"],
            "similar_sounds_url": "https://cdn.autosound.ai/samples/valve_tick.mp3"
          }
        ],
        "secondary_observations": [
          {
            "type": "normal_operation",
            "description": "Fuel injector clicking is within normal range",
            "confidence": 0.92
          }
        ],
        "audio_quality": {
          "overall_score": 0.85,
          "noise_level": "low",
          "clarity": "good",
          "recommendations": []
        }
      },
      "ai_summary": "Your engine is showing early signs of valve train wear, specifically a valve tick that should be addressed within the next 2 weeks. While not immediately critical, continued driving without repair could lead to increased wear. I recommend visiting a certified mechanic for a valve adjustment or lifter inspection.",
      "comparison": {
        "previous_diagnostic_id": "diag_old456",
        "changes": [
          {
            "fault_type": "valve_tick",
            "trend": "new",
            "severity_change": null
          }
        ]
      },
      "created_at": "2024-11-28T10:30:00Z",
      "completed_at": "2024-11-28T10:30:04Z",
      "processing_time_ms": 4200
    }
  }
}
```

---

### 4.5.3 List Diagnostics (History)

**GET** `/diagnostics`

Returns user's diagnostic history.

**Query Parameters:**

| Parameter | Type | Description |
|-----------|------|-------------|
| vehicle_id | string | Filter by vehicle |
| status | string | Filter by status (`pending`, `processing`, `completed`, `failed`) |
| vehicle_area | string | Filter by area |
| severity | string | Filter by result severity |
| date_from | string | Start date (ISO8601) |
| date_to | string | End date (ISO8601) |
| limit | int | Results per page (default: 20) |
| offset | int | Pagination offset |

**Response (200 OK):**
```json
{
  "success": true,
  "data": {
    "diagnostics": [
      {
        "id": "diag_new123abc456",
        "status": "completed",
        "vehicle": {
          "id": "veh_xyz789abc123",
          "nickname": "My Honda"
        },
        "vehicle_area": "engine",
        "overall_status": "issues_found",
        "primary_fault": {
          "type": "valve_tick",
          "severity": "medium",
          "confidence": 0.87
        },
        "faults_count": 1,
        "created_at": "2024-11-28T10:30:00Z"
      }
    ],
    "pagination": {
      "total": 23,
      "limit": 20,
      "offset": 0,
      "has_more": true
    },
    "summary": {
      "total_diagnostics": 23,
      "issues_found": 8,
      "healthy_scans": 15
    }
  }
}
```

---

### 4.5.4 Get Diagnostic Report (PDF)

**GET** `/diagnostics/{diagnostic_id}/report`

Generates downloadable PDF report.

**Query Parameters:**

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| format | string | pdf | `pdf` or `json` |
| language | string | en | Report language |
| include_recommendations | bool | true | Include repair recommendations |
| include_shop_listings | bool | false | Include nearby shop listings |

**Response (200 OK):**
```
Content-Type: application/pdf
Content-Disposition: attachment; filename="diagnostic_report_diag_new123.pdf"

<PDF binary data>
```

---

### 4.5.5 Compare Diagnostics

**POST** `/diagnostics/compare`

Compares multiple diagnostic records to show trends.

**Request Body:**
```json
{
  "diagnostic_ids": ["diag_123", "diag_456", "diag_789"]
}
```

**Response (200 OK):**
```json
{
  "success": true,
  "data": {
    "comparison": {
      "vehicle_id": "veh_xyz789abc123",
      "diagnostics": [
        {
          "id": "diag_123",
          "date": "2024-09-15T10:00:00Z",
          "health_score": 95,
          "faults": []
        },
        {
          "id": "diag_456",
          "date": "2024-10-20T10:00:00Z",
          "health_score": 88,
          "faults": ["minor_belt_noise"]
        },
        {
          "id": "diag_789",
          "date": "2024-11-28T10:00:00Z",
          "health_score": 72,
          "faults": ["valve_tick", "minor_belt_noise"]
        }
      ],
      "trends": {
        "health_score_trend": "declining",
        "new_faults": ["valve_tick"],
        "resolved_faults": [],
        "persistent_faults": ["minor_belt_noise"]
      },
      "analysis": "Vehicle health has declined over the past 3 months. A new valve tick issue was detected in the latest scan. The belt noise persists and may require attention."
    }
  }
}
```

---

### 4.5.6 Delete Diagnostic

**DELETE** `/diagnostics/{diagnostic_id}`

Deletes a diagnostic record.

**Response (204 No Content)**

---

## 4.6 Real-Time Monitoring Endpoints

### 4.6.1 Start Monitoring Session

**POST** `/monitoring/sessions`

Initiates a real-time monitoring session.

**Request Body:**
```json
{
  "vehicle_id": "veh_xyz789abc123",
  "mode": "driving",
  "alert_threshold": "medium",
  "device_info": {
    "device_id": "device_abc",
    "os": "iOS",
    "microphone_quality": "high"
  }
}
```

**Response (201 Created):**
```json
{
  "success": true,
  "data": {
    "session": {
      "id": "mon_session_123",
      "vehicle_id": "veh_xyz789abc123",
      "status": "active",
      "mode": "driving",
      "started_at": "2024-11-28T11:00:00Z",
      "websocket_url": "wss://api.autosound.ai/ws/monitoring/mon_session_123",
      "stream_config": {
        "chunk_duration_ms": 5000,
        "sample_rate": 16000,
        "format": "wav"
      }
    }
  }
}
```

---

### 4.6.2 End Monitoring Session

**POST** `/monitoring/sessions/{session_id}/end`

Ends an active monitoring session.

**Response (200 OK):**
```json
{
  "success": true,
  "data": {
    "session": {
      "id": "mon_session_123",
      "status": "completed",
      "started_at": "2024-11-28T11:00:00Z",
      "ended_at": "2024-11-28T12:30:00Z",
      "duration_minutes": 90,
      "summary": {
        "chunks_analyzed": 1080,
        "anomalies_detected": 2,
        "alerts_sent": 1,
        "average_health_score": 82
      },
      "anomalies": [
        {
          "timestamp": "2024-11-28T11:45:23Z",
          "type": "unusual_vibration",
          "severity": "low",
          "confidence": 0.72,
          "action_taken": "logged"
        },
        {
          "timestamp": "2024-11-28T12:15:08Z",
          "type": "brake_squeal",
          "severity": "medium",
          "confidence": 0.85,
          "action_taken": "alert_sent"
        }
      ]
    }
  }
}
```

---

## 4.7 Repair Shop Endpoints

### 4.7.1 Search Repair Shops

**GET** `/shops`

Searches for nearby repair shops.

**Query Parameters:**

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| latitude | float | required | User latitude |
| longitude | float | required | User longitude |
| radius_km | float | 25 | Search radius |
| specialty | string | - | Filter by specialty |
| rating_min | float | - | Minimum rating |
| verified_only | bool | false | Only verified shops |
| open_now | bool | false | Currently open |
| sort | string | distance | `distance`, `rating`, `price` |
| limit | int | 20 | Results per page |

**Response (200 OK):**
```json
{
  "success": true,
  "data": {
    "shops": [
      {
        "id": "shop_abc123",
        "name": "Elite Auto Repair",
        "address": {
          "street": "123 Main Street",
          "city": "San Francisco",
          "state": "CA",
          "zip": "94102",
          "country": "US"
        },
        "location": {
          "latitude": 37.7849,
          "longitude": -122.4094
        },
        "distance_km": 2.3,
        "phone": "+1-415-555-0123",
        "website": "https://eliteautorepair.com",
        "rating": 4.7,
        "review_count": 234,
        "verified": true,
        "specialties": ["engine", "transmission", "brakes"],
        "certifications": ["ASE", "AAA Approved"],
        "hours": {
          "monday": {"open": "08:00", "close": "18:00"},
          "tuesday": {"open": "08:00", "close": "18:00"},
          "wednesday": {"open": "08:00", "close": "18:00"},
          "thursday": {"open": "08:00", "close": "18:00"},
          "friday": {"open": "08:00", "close": "18:00"},
          "saturday": {"open": "09:00", "close": "14:00"},
          "sunday": null
        },
        "is_open_now": true,
        "logo_url": "https://cdn.autosound.ai/shops/elite_logo.png",
        "price_range": "$$",
        "accepts_app_booking": true,
        "estimated_wait_days": 2
      }
    ],
    "pagination": {
      "total": 45,
      "limit": 20,
      "offset": 0,
      "has_more": true
    }
  }
}
```

---

### 4.7.2 Request Quote

**POST** `/shops/{shop_id}/quotes`

Requests a repair quote from a shop.

**Request Body:**
```json
{
  "vehicle_id": "veh_xyz789abc123",
  "diagnostic_id": "diag_new123abc456",
  "services_requested": ["valve_adjustment", "oil_change"],
  "notes": "Valve tick detected by AutoSound AI diagnostic",
  "preferred_dates": ["2024-12-02", "2024-12-03", "2024-12-04"],
  "contact_preference": "app"
}
```

**Response (201 Created):**
```json
{
  "success": true,
  "data": {
    "quote_request": {
      "id": "quote_req_456",
      "shop_id": "shop_abc123",
      "status": "pending",
      "vehicle": {
        "id": "veh_xyz789abc123",
        "make": "Honda",
        "model": "Accord",
        "year": 2020
      },
      "services_requested": ["valve_adjustment", "oil_change"],
      "created_at": "2024-11-28T12:00:00Z",
      "expected_response_by": "2024-11-29T12:00:00Z"
    }
  }
}
```

---

### 4.7.3 Book Appointment

**POST** `/shops/{shop_id}/appointments`

Books a service appointment.

**Request Body:**
```json
{
  "vehicle_id": "veh_xyz789abc123",
  "diagnostic_id": "diag_new123abc456",
  "quote_id": "quote_456",
  "scheduled_date": "2024-12-02",
  "scheduled_time": "09:00",
  "services": ["valve_adjustment"],
  "notes": "Key will be in the drop box",
  "drop_off": true,
  "contact_phone": "+1234567890"
}
```

**Response (201 Created):**
```json
{
  "success": true,
  "data": {
    "appointment": {
      "id": "appt_789",
      "shop": {
        "id": "shop_abc123",
        "name": "Elite Auto Repair",
        "address": "123 Main Street, San Francisco, CA"
      },
      "vehicle_id": "veh_xyz789abc123",
      "scheduled_at": "2024-12-02T09:00:00Z",
      "status": "confirmed",
      "services": ["valve_adjustment"],
      "estimated_cost": {
        "min": 150,
        "max": 400
      },
      "estimated_duration": "1-2 hours",
      "confirmation_code": "ASAI-2024-789",
      "created_at": "2024-11-28T12:30:00Z"
    }
  }
}
```

---

## 4.8 Fleet Management Endpoints

### 4.8.1 Get Fleet Dashboard

**GET** `/fleets/{fleet_id}/dashboard`

Returns fleet overview and statistics.

**Response (200 OK):**
```json
{
  "success": true,
  "data": {
    "fleet": {
      "id": "fleet_123",
      "name": "ABC Delivery Fleet",
      "vehicles_count": 25
    },
    "health_overview": {
      "healthy": 18,
      "needs_attention": 5,
      "critical": 2,
      "average_health_score": 78
    },
    "recent_alerts": [
      {
        "id": "alert_001",
        "vehicle": {
          "id": "veh_fleet_01",
          "nickname": "Truck #12"
        },
        "fault_type": "brake_pad_wear",
        "severity": "high",
        "detected_at": "2024-11-28T08:00:00Z",
        "acknowledged": false
      }
    ],
    "maintenance_due": [
      {
        "vehicle_id": "veh_fleet_03",
        "vehicle_nickname": "Van #5",
        "service": "Oil Change",
        "due_date": "2024-12-01"
      }
    ],
    "statistics": {
      "total_diagnostics_this_month": 156,
      "issues_detected": 23,
      "issues_resolved": 18,
      "downtime_hours": 42,
      "cost_saved_estimate": 8500
    }
  }
}
```

---

## 4.9 Subscription & Billing Endpoints

### 4.9.1 Get Subscription Plans

**GET** `/subscriptions/plans`

Returns available subscription plans.

**Response (200 OK):**
```json
{
  "success": true,
  "data": {
    "plans": [
      {
        "id": "plan_free",
        "name": "Free",
        "price": 0,
        "currency": "USD",
        "interval": "month",
        "features": {
          "scans_per_month": 5,
          "max_vehicles": 1,
          "history_days": 30,
          "real_time_monitoring": false,
          "priority_support": false,
          "api_access": false
        }
      },
      {
        "id": "plan_plus",
        "name": "Plus",
        "price": 4.99,
        "currency": "USD",
        "interval": "month",
        "features": {
          "scans_per_month": 50,
          "max_vehicles": 3,
          "history_days": 365,
          "real_time_monitoring": false,
          "priority_support": false,
          "api_access": false
        }
      },
      {
        "id": "plan_pro",
        "name": "Pro",
        "price": 9.99,
        "currency": "USD",
        "interval": "month",
        "features": {
          "scans_per_month": -1,
          "max_vehicles": 10,
          "history_days": -1,
          "real_time_monitoring": true,
          "priority_support": true,
          "api_access": false
        }
      }
    ]
  }
}
```

---

## 4.10 WebSocket API

### 4.10.1 Diagnostic Progress WebSocket

**URL:** `wss://api.autosound.ai/ws/diagnostics/{diagnostic_id}`

**Authentication:** Query parameter `token={access_token}`

**Server → Client Messages:**

```json
// Processing started
{
  "type": "status",
  "status": "processing",
  "step": "uploading",
  "progress": 0.1
}

// Processing progress
{
  "type": "status",
  "status": "processing",
  "step": "analyzing",
  "progress": 0.5,
  "message": "Analyzing audio frequencies..."
}

// Completed
{
  "type": "completed",
  "diagnostic_id": "diag_new123abc456",
  "results": {
    // Full diagnostic results object
  }
}

// Error
{
  "type": "error",
  "code": "ANALYSIS_FAILED",
  "message": "Unable to analyze audio. Please try recording again."
}
```

---

### 4.10.2 Real-Time Monitoring WebSocket

**URL:** `wss://api.autosound.ai/ws/monitoring/{session_id}`

**Client → Server (Audio Stream):**
```json
{
  "type": "audio_chunk",
  "data": "<base64_encoded_audio>",
  "timestamp": "2024-11-28T11:00:05.123Z",
  "chunk_index": 1
}
```

**Server → Client (Analysis Results):**
```json
// Normal status
{
  "type": "analysis",
  "timestamp": "2024-11-28T11:00:05.500Z",
  "status": "normal",
  "health_score": 92,
  "anomaly_detected": false
}

// Anomaly detected
{
  "type": "alert",
  "timestamp": "2024-11-28T11:45:23.000Z",
  "anomaly": {
    "type": "unusual_vibration",
    "severity": "low",
    "confidence": 0.72,
    "description": "Unusual vibration pattern detected"
  },
  "recommendation": "Monitor closely. If persists, perform a full diagnostic scan."
}
```

---

## 4.11 Error Codes Reference

| Code | HTTP Status | Description |
|------|-------------|-------------|
| `AUTH_INVALID_CREDENTIALS` | 401 | Invalid email or password |
| `AUTH_TOKEN_EXPIRED` | 401 | Access token has expired |
| `AUTH_TOKEN_INVALID` | 401 | Invalid or malformed token |
| `AUTH_EMAIL_EXISTS` | 409 | Email already registered |
| `AUTH_ACCOUNT_DISABLED` | 403 | Account has been disabled |
| `VALIDATION_ERROR` | 422 | Request validation failed |
| `VEHICLE_NOT_FOUND` | 404 | Vehicle not found |
| `VEHICLE_LIMIT_REACHED` | 403 | Maximum vehicles reached for plan |
| `DIAGNOSTIC_NOT_FOUND` | 404 | Diagnostic not found |
| `DIAGNOSTIC_PROCESSING` | 409 | Diagnostic still processing |
| `AUDIO_INVALID_FORMAT` | 400 | Unsupported audio format |
| `AUDIO_TOO_SHORT` | 400 | Audio recording too short (<5s) |
| `AUDIO_TOO_LONG` | 400 | Audio recording too long (>60s) |
| `AUDIO_POOR_QUALITY` | 400 | Audio quality insufficient |
| `SCAN_LIMIT_REACHED` | 403 | Monthly scan limit reached |
| `SHOP_NOT_FOUND` | 404 | Repair shop not found |
| `APPOINTMENT_CONFLICT` | 409 | Time slot not available |
| `SUBSCRIPTION_REQUIRED` | 403 | Feature requires subscription |
| `RATE_LIMIT_EXCEEDED` | 429 | Too many requests |
| `INTERNAL_ERROR` | 500 | Internal server error |
| `SERVICE_UNAVAILABLE` | 503 | Service temporarily unavailable |

---

## 4.12 Rate Limits

| Endpoint Type | Rate Limit | Window |
|---------------|------------|--------|
| Authentication | 10 requests | 1 minute |
| Diagnostic Upload | 5 requests | 1 minute |
| Standard API | 100 requests | 1 minute |
| Search Endpoints | 30 requests | 1 minute |
| WebSocket | 1 connection | per session |

**Rate Limit Response Headers:**
```
X-RateLimit-Limit: 100
X-RateLimit-Remaining: 95
X-RateLimit-Reset: 1701172800
```

---

# 5. Data Models

## 5.1 Core Entities

### User Model

```python
class User:
    id: UUID                    # Primary key
    email: str                  # Unique, indexed
    password_hash: str          # bcrypt hashed
    name: str                   # Display name
    phone: Optional[str]        # E.164 format
    avatar_url: Optional[str]   # CDN URL
    subscription_plan: str      # free, plus, pro
    subscription_status: str    # active, cancelled, expired
    email_verified: bool        # Email verification status
    created_at: datetime        # Account creation
    updated_at: datetime        # Last update
    last_login: datetime        # Last login timestamp
    preferences: JSON           # User preferences
```

### Vehicle Model

```python
class Vehicle:
    id: UUID                    # Primary key
    user_id: UUID               # Foreign key to User
    nickname: str               # User-given name
    make: str                   # Manufacturer
    model: str                  # Model name
    year: int                   # Year of manufacture
    engine_type: Optional[str]  # Engine specification
    transmission: str           # manual, automatic, cvt
    fuel_type: str              # gasoline, diesel, electric, hybrid
    vin: Optional[str]          # Vehicle Identification Number
    mileage: Optional[int]      # Current odometer reading
    photo_url: Optional[str]    # Vehicle photo
    health_score: Optional[int] # 0-100 health score
    notes: Optional[str]        # User notes
    created_at: datetime
    updated_at: datetime
```

### Diagnostic Model

```python
class Diagnostic:
    id: UUID                    # Primary key
    user_id: UUID               # Foreign key to User
    vehicle_id: UUID            # Foreign key to Vehicle
    status: str                 # pending, processing, completed, failed
    recording_type: str         # quick_scan, full_scan, real_time, pre_purchase
    vehicle_area: str           # engine, brakes, suspension, etc.
    audio_file_url: str         # S3 URL to audio file
    spectrogram_url: Optional[str]  # Generated spectrogram image
    duration_seconds: float     # Recording duration
    device_info: JSON           # Device metadata
    location: Optional[JSON]    # GPS coordinates
    notes: Optional[str]        # User notes
    created_at: datetime
    completed_at: Optional[datetime]
    processing_time_ms: Optional[int]
```

### DiagnosticResult Model

```python
class DiagnosticResult:
    id: UUID                    # Primary key
    diagnostic_id: UUID         # Foreign key to Diagnostic
    fault_type: str             # Fault classification
    category: str               # engine, brakes, etc.
    subcategory: str            # valvetrain, friction, etc.
    confidence: float           # 0.0-1.0 confidence score
    severity: str               # critical, high, medium, low, info
    severity_score: int         # 1-10 numerical severity
    description: str            # Human-readable description
    technical_details: JSON     # Technical analysis data
    recommendation: JSON        # Repair recommendation
    estimated_cost_min: Optional[int]
    estimated_cost_max: Optional[int]
    created_at: datetime
```

## 5.2 Fault Classification Taxonomy

```
VEHICLE_SOUNDS
├── ENGINE
│   ├── Combustion
│   │   ├── engine_knock
│   │   ├── engine_misfire
│   │   ├── detonation_ping
│   │   └── pre_ignition
│   ├── Valvetrain
│   │   ├── valve_tick
│   │   ├── lifter_noise
│   │   ├── camshaft_wear
│   │   └── rocker_arm_noise
│   ├── Bottom_End
│   │   ├── rod_bearing_knock
│   │   ├── main_bearing_rumble
│   │   ├── piston_slap
│   │   └── crankshaft_noise
│   └── Timing
│       ├── timing_belt_whine
│       ├── timing_chain_rattle
│       └── tensioner_failure
├── EXHAUST
│   ├── exhaust_leak
│   ├── catalytic_converter_rattle
│   ├── muffler_damage
│   ├── resonator_buzz
│   └── exhaust_manifold_leak
├── BRAKES
│   ├── Friction
│   │   ├── brake_pad_wear_squeal
│   │   ├── brake_pad_metal_grinding
│   │   └── glazed_rotor
│   ├── Mechanical
│   │   ├── warped_rotor_pulsation
│   │   ├── caliper_sticking
│   │   ├── brake_drum_scrape
│   │   └── loose_caliper
│   └── Hydraulic
│       ├── abs_pump_buzz
│       └── brake_booster_hiss
├── SUSPENSION
│   ├── Struts_Shocks
│   │   ├── strut_mount_knock
│   │   ├── shock_absorber_clunk
│   │   └── coil_spring_creak
│   ├── Linkages
│   │   ├── ball_joint_pop
│   │   ├── tie_rod_clunk
│   │   ├── sway_bar_link_rattle
│   │   └── control_arm_bushing
│   └── Bearings
│       ├── wheel_bearing_hum
│       ├── cv_joint_click
│       └── hub_assembly_growl
├── TRANSMISSION
│   ├── Manual
│   │   ├── gear_grinding
│   │   ├── synchro_wear
│   │   ├── clutch_chatter
│   │   └── throwout_bearing
│   └── Automatic
│       ├── torque_converter_shudder
│       ├── planetary_gear_whine
│       └── valve_body_clunk
├── BELTS_PULLEYS
│   ├── serpentine_belt_squeal
│   ├── tensioner_bearing_chirp
│   ├── idler_pulley_whine
│   ├── alternator_bearing
│   └── ac_compressor_rattle
├── STEERING
│   ├── power_steering_whine
│   ├── rack_and_pinion_clunk
│   ├── steering_column_creak
│   └── steering_pump_groan
└── ELECTRICAL
    ├── starter_motor_grind
    ├── alternator_whine
    └── relay_click
```

---

# 6. Use Cases

## 6.1 Core Use Cases

### UC-001: Quick Sound Check

| Attribute | Description |
|-----------|-------------|
| **Actor** | Any registered user |
| **Trigger** | User hears an unusual sound or wants routine check |
| **Preconditions** | User has account, vehicle registered |
| **Main Flow** | 1. User opens app and selects "Quick Scan" |
|  | 2. App prompts user to select vehicle area |
|  | 3. User records 10-30 seconds of audio |
|  | 4. System analyzes and returns results in <5 seconds |
|  | 5. User views diagnosis with confidence score |
|  | 6. User can save, share, or take action |
| **Postconditions** | Diagnostic saved to history |
| **Alternative Flows** | Poor audio quality → Prompt to re-record |
| **Success Metrics** | Time to result <5s, User satisfaction >4/5 |

---

### UC-002: Comprehensive Vehicle Health Scan

| Attribute | Description |
|-----------|-------------|
| **Actor** | Vehicle owner, Fleet manager |
| **Trigger** | Scheduled maintenance check or pre-trip inspection |
| **Preconditions** | Premium subscription, vehicle registered |
| **Main Flow** | 1. User selects "Full Scan" mode |
|  | 2. App guides through 6-point audio capture |
|  | 3. System performs multi-point analysis |
|  | 4. Generates comprehensive health report |
|  | 5. Compares with historical data |
|  | 6. Provides maintenance timeline recommendations |
| **Postconditions** | Full report generated, health score updated |

---

### UC-003: Real-Time Driving Monitoring

| Attribute | Description |
|-----------|-------------|
| **Actor** | Fleet manager, Professional driver |
| **Trigger** | Continuous monitoring during driving |
| **Preconditions** | Pro subscription, vehicle registered |
| **Main Flow** | 1. User mounts phone and starts monitoring |
|  | 2. App continuously analyzes ambient sounds |
|  | 3. AI detects anomalies against baseline |
|  | 4. Immediate alert if critical issue detected |
|  | 5. Session ends with summary report |
|  | 6. Data synced to fleet dashboard |
| **Postconditions** | Session summary saved, alerts logged |

---

### UC-004: Pre-Purchase Vehicle Inspection

| Attribute | Description |
|-----------|-------------|
| **Actor** | Used car buyer |
| **Trigger** | Considering purchasing a used vehicle |
| **Main Flow** | 1. User selects "Pre-Purchase Scan" |
|  | 2. Guided multi-point inspection with checklist |
|  | 3. Records sounds from all major systems |
|  | 4. System flags potential issues |
|  | 5. Generates buyer's report with risk assessment |
|  | 6. Estimates potential repair costs |
| **Postconditions** | Buyer report generated |

---

### UC-005: Mechanic Shop Workflow

| Attribute | Description |
|-----------|-------------|
| **Actor** | Professional mechanic |
| **Trigger** | Customer arrives with complaint |
| **Main Flow** | 1. Mechanic records customer's vehicle |
|  | 2. System provides preliminary diagnosis |
|  | 3. Mechanic confirms or refines diagnosis |
|  | 4. System generates customer-friendly report |
|  | 5. Report shared with customer via app/email |
|  | 6. Customer approves recommended repairs |
| **Postconditions** | Service order created |

---

### UC-006: Emergency Roadside Diagnosis

| Attribute | Description |
|-----------|-------------|
| **Actor** | Stranded driver |
| **Trigger** | Vehicle issue while driving |
| **Main Flow** | 1. User reports emergency situation |
|  | 2. Quick audio capture of issue |
|  | 3. System provides severity assessment |
|  | 4. Determines if safe to continue driving |
|  | 5. Connects to roadside assistance if needed |
|  | 6. Shares diagnosis with responding service |
| **Postconditions** | Emergency logged, assistance dispatched |

---

### UC-007: Predictive Maintenance Alert

| Attribute | Description |
|-----------|-------------|
| **Actor** | Vehicle owner (automated trigger) |
| **Trigger** | AI detects degradation pattern across scans |
| **Main Flow** | 1. System analyzes historical sound data |
|  | 2. Detects gradual changes indicating wear |
|  | 3. Predicts likely failure timeframe |
|  | 4. Sends proactive notification |
|  | 5. User schedules preventive maintenance |
|  | 6. Tracks issue until resolved |
| **Postconditions** | Maintenance scheduled, alert resolved |

---

### UC-008: Fleet Health Dashboard Review

| Attribute | Description |
|-----------|-------------|
| **Actor** | Fleet manager |
| **Trigger** | Daily/weekly fleet review |
| **Main Flow** | 1. Manager opens fleet dashboard |
|  | 2. Views overall fleet health metrics |
|  | 3. Reviews critical alerts and acknowledgements |
|  | 4. Assigns maintenance tasks to drivers |
|  | 5. Generates weekly report for management |
|  | 6. Schedules bulk maintenance appointments |
| **Postconditions** | Tasks assigned, report generated |

---

### UC-009: Community Sound Contribution

| Attribute | Description |
|-----------|-------------|
| **Actor** | Mechanic, Enthusiast |
| **Trigger** | Encountering rare or unusual fault |
| **Main Flow** | 1. User records unique vehicle sound |
|  | 2. Tags with verified diagnosis |
|  | 3. Uploads to community library |
|  | 4. Sound reviewed by experts |
|  | 5. Added to training dataset |
|  | 6. Contributor earns rewards/recognition |
| **Postconditions** | Sound added to library, contributor credited |

---

## 6.2 Additional Use Cases

| UC ID | Name | Primary Actor | Description |
|-------|------|---------------|-------------|
| UC-010 | Insurance Claim Documentation | Vehicle owner | Generate timestamped diagnostic evidence for claims |
| UC-011 | Dealership Service Upsell | Service advisor | Identify additional service needs during routine visits |
| UC-012 | Driving School Training | Instructor | Teach students to recognize vehicle sounds |
| UC-013 | Remote Mechanic Consultation | Vehicle owner | Share diagnostics for remote expert consultation |
| UC-014 | Multi-Language Support | Any user | Access app in preferred language |
| UC-015 | Offline Mode | Any user | Record sounds without connectivity, sync later |
| UC-016 | Vehicle Transfer | Seller/Buyer | Transfer vehicle history to new owner |
| UC-017 | OBD Integration | Tech user | Combine audio with OBD-II diagnostic codes |
| UC-018 | Social Sharing | Any user | Share diagnostic results on social media |
| UC-019 | Compare Similar Vehicles | Used car buyer | Compare health of multiple vehicles |
| UC-020 | Maintenance Cost Tracking | Fleet manager | Track maintenance expenses over time |

---

# 7. Technical Specifications

## 7.1 Audio Processing Specifications

### Input Requirements

| Parameter | Specification |
|-----------|---------------|
| **Supported Formats** | WAV, MP3, M4A, AAC, FLAC |
| **Sample Rate** | 16kHz minimum, 44.1kHz/48kHz recommended |
| **Bit Depth** | 16-bit minimum |
| **Channels** | Mono (stereo converted to mono) |
| **Duration** | 5-60 seconds |
| **Max File Size** | 50MB |

### Preprocessing Pipeline

| Step | Operation | Parameters |
|------|-----------|------------|
| 1 | Format Conversion | Convert to WAV |
| 2 | Resampling | 16kHz target |
| 3 | Mono Conversion | Average channels |
| 4 | Noise Reduction | Spectral subtraction |
| 5 | Normalization | -3dB peak |
| 6 | Segmentation | 4-second windows, 50% overlap |
| 7 | Silence Removal | <-60dB threshold |

### Feature Extraction

| Feature | Parameters | Output Shape |
|---------|------------|--------------|
| Mel Spectrogram | 128 mel bands, 1024 FFT | (128, T) |
| MFCC | 40 coefficients | (40, T) |
| Delta MFCC | 1st derivative | (40, T) |
| Delta² MFCC | 2nd derivative | (40, T) |
| Spectral Centroid | Per frame | (1, T) |
| Spectral Rolloff | 85% energy | (1, T) |

## 7.2 ML Model Specifications

### Audio Spectrogram Transformer (AST)

| Parameter | Value |
|-----------|-------|
| **Architecture** | Vision Transformer adapted for audio |
| **Input** | 128×1024 Mel spectrogram |
| **Patch Size** | 16×16 |
| **Embedding Dimension** | 768 |
| **Transformer Layers** | 12 |
| **Attention Heads** | 12 |
| **MLP Dimension** | 3072 |
| **Output Classes** | 52 (fault types) |
| **Parameters** | ~87M |
| **Inference Time** | <500ms (GPU), <2s (CPU) |

### Training Configuration

| Parameter | Value |
|-----------|-------|
| **Framework** | PyTorch 2.0 + PyTorch Lightning |
| **Optimizer** | AdamW |
| **Learning Rate** | 1e-4 (cosine decay) |
| **Batch Size** | 32 (distributed: 256) |
| **Training Data** | 500K+ labeled samples |
| **Validation Split** | 10% |
| **Test Split** | 10% |
| **Augmentation** | Time shift, pitch shift, noise injection |
| **Mixed Precision** | FP16/BF16 |

### Performance Targets

| Metric | Target | Achieved |
|--------|--------|----------|
| **Top-1 Accuracy** | >85% | 89.2% |
| **Top-3 Accuracy** | >95% | 97.1% |
| **Precision (avg)** | >85% | 87.3% |
| **Recall (avg)** | >85% | 86.8% |
| **F1 Score (avg)** | >85% | 87.0% |
| **Inference Latency** | <500ms | 420ms |

## 7.3 API Performance Specifications

| Endpoint | Target Latency (p95) | Target Throughput |
|----------|---------------------|-------------------|
| Auth endpoints | <200ms | 1000 req/s |
| Vehicle CRUD | <100ms | 2000 req/s |
| Diagnostic upload | <1s | 100 req/s |
| Diagnostic results | <500ms | 500 req/s |
| Shop search | <300ms | 500 req/s |
| WebSocket messages | <50ms | 10000 msg/s |

## 7.4 Infrastructure Specifications

### Production Environment

| Component | Specification |
|-----------|---------------|
| **API Servers** | 5x c5.2xlarge (8 vCPU, 16GB RAM) |
| **ML Inference** | 3x p3.2xlarge (V100 GPU, 16GB VRAM) |
| **Database** | RDS PostgreSQL r5.2xlarge (Multi-AZ) |
| **Cache** | ElastiCache Redis r6g.large (cluster) |
| **Message Queue** | Amazon MQ (RabbitMQ) |
| **Storage** | S3 Standard + Glacier |
| **CDN** | CloudFront (global edge) |

### Scaling Thresholds

| Metric | Scale Up | Scale Down |
|--------|----------|------------|
| CPU Utilization | >70% | <30% |
| Memory Utilization | >80% | <40% |
| Request Queue | >100 | <10 |
| GPU Utilization | >80% | <40% |

---

# 8. Appendices

## 8.1 Competitive Analysis

| Competitor | Strengths | Weaknesses | Our Advantage |
|------------|-----------|------------|---------------|
| **FIXD** | OBD integration, established brand | Hardware required, subscription cost | No hardware needed |
| **Car Scanner** | Wide vehicle support, detailed data | Complex UI, technical focus | Simpler, audio-based |
| **BlueDriver** | Professional features, accuracy | Expensive hardware + subscription | Freemium, accessible |
| **RepairPal** | Repair estimates, shop network | No diagnostics capability | Integrated diagnosis |
| **Drivvo** | Fleet management, fuel tracking | No diagnostic features | AI-powered diagnostics |

## 8.2 Risk Assessment

| Risk | Impact | Probability | Mitigation |
|------|--------|-------------|------------|
| Low accuracy on edge cases | High | Medium | Continuous learning, expert review pipeline |
| Privacy concerns with audio | Medium | Medium | Transparent policy, on-device processing option |
| Competition from OEMs | High | High | Focus on used/multi-brand vehicles |
| User adoption barriers | High | Medium | Freemium model, viral sharing features |
| Liability for wrong diagnosis | High | Low | Clear disclaimers, recommendation-only approach |
| Audio quality inconsistency | Medium | High | Adaptive noise filtering, recording guidance |
| Data security breach | High | Low | Encryption, compliance, regular audits |
| ML model degradation | Medium | Medium | Continuous monitoring, A/B testing |

## 8.3 Glossary

| Term | Definition |
|------|------------|
| **AST** | Audio Spectrogram Transformer - deep learning model for audio classification |
| **DTC** | Diagnostic Trouble Code - standardized codes from OBD systems |
| **Mel Spectrogram** | Visual representation of audio frequencies using mel scale |
| **MFCC** | Mel-frequency cepstral coefficients - audio feature representation |
| **OBD-II** | On-Board Diagnostics version 2 - vehicle diagnostic standard |
| **VIN** | Vehicle Identification Number - unique 17-character vehicle identifier |
| **Confidence Score** | Probability (0-1) that the model's prediction is correct |
| **Severity Score** | 1-10 rating of how urgent a detected fault is |
| **Health Score** | 0-100 overall vehicle health rating based on diagnostics |

## 8.4 Development Timeline

### Phase 1: MVP (Months 1-4)
- [ ] Core audio classification model trained
- [ ] FastAPI backend deployed
- [ ] Flutter app with basic scanning
- [ ] User authentication system
- [ ] Vehicle profile management
- [ ] Basic diagnostic results display
- [ ] Alpha testing complete

### Phase 2: Enhancement (Months 5-8)
- [ ] Expanded fault detection (50+ types)
- [ ] Repair shop marketplace
- [ ] Detailed repair guides
- [ ] Real-time monitoring
- [ ] Premium subscription launch
- [ ] Beta testing complete
- [ ] App store launch

### Phase 3: Scale (Months 9-12)
- [ ] Fleet management dashboard
- [ ] OBD-II integration
- [ ] Predictive maintenance AI
- [ ] Enterprise partnerships
- [ ] International expansion
- [ ] Series A fundraising

---

## Document Control

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | Nov 2025 | Product Team | Initial release |

---

*End of Document - AutoSound AI Complete Technical Documentation v1.0*