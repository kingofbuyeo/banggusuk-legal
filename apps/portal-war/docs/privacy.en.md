# Privacy Policy — Portal War on Earth

> **This is a draft. Do not publish before legal review.**
> `{{운영배포일}}` is filled in with the first production release date.
>
> The Korean text is the original. This English version is provided for the
> convenience of players outside Korea; if the two differ, the Korean text governs.

- Version: **v1.3 revision draft — not yet effective (AdMob preparation)**
- Effective date: {{운영배포일}}

---

Kim Yongchul (the "Operator") establishes this policy under Article 30 of the Personal
Information Protection Act of the Republic of Korea, in order to protect users' personal
information and to handle related complaints promptly.

## 1. What is collected, and how

The Operator processes information needed for the Service and separately opted-in journal improvement data.
Planned advertising SDK processing and choices are described separately in draft section 1-6.

### 1-1. Sign-up and sign-in (required)

| Item | Description |
|---|---|
| Apple unique identifier | the user identifier supplied by Sign in with Apple |
| Email address | only where Apple supplies one. If the user chooses **Hide My Email**, the Operator cannot know the real address and receives only Apple's relay address |
| Callsign | the in-game display name the user chooses |

The Operator **does not collect passwords.** Authentication is performed by Apple.

### 1-2. Generated or collected automatically during use

| Item | Description |
|---|---|
| Device identifier | the value linked to the token issued to keep the user signed in |
| Access time | the time of most recent access |
| Game progress records | level, experience, items held, mission progress, bestiary, and the like |
| **Location information** | described separately in section 2 below |

### 1-3. Kept on the device only, never sent to the server

- **Camera images**: used in real time to compose the augmented-reality view. They are
  neither stored nor transmitted.
- **Photographs taken**: when the user uses the capture feature, the photo is saved **only
  to the photo library on the user's own device**.

### 1-4. Journal visit measurement (optional)

Only after separate consent, the Operator records the following to improve the journal and measure
return visits. The default is disabled. Declining does not affect gameplay or rewards.

| Item | Purpose and retention |
|---|---|
| Account identifier and UTC journal visit dates | Visit and return-visit analysis. The latest 90 UTC dates are retained; older records are purged hourly |
| First visit date after consent | Initial participation cohort. Retained until withdrawal or account deletion |
| Choice, notice version and change time | Applying and confirming the current choice. Retained until account deletion |

Measurement requests do not add location or a device identifier. They are linked to the authenticated
account and **are not anonymous statistics**. This choice is separate from local usage statistics and map SDK processing.

Withdraw through **Journal measurement settings → Decline / withdraw and delete visits**.
Once the server confirms withdrawal, collection stops and measured visit dates and the first date are
deleted. The choice, notice version and change time remain until account deletion. If communication
fails, check the status and retry. Visits from periods without consent are not collected retroactively.

### 1-5. Google Maps display

Maps use Google Maps SDK for iOS. The app passes the displayed map's centre coordinates to the SDK.
Map service processing differs from the feature that sends only cell identifiers to the game server.

The Google Maps privacy manifest in the current release build declares device identifiers, other data,
crash and performance information, and product interaction. It declares app functionality and analytics
for device identifiers and analytics for the remaining categories, and does not declare advertising tracking.
This processing is not switched on or off by the optional journal measurement choice.
This advertising-tracking description is limited to Maps, not AdMob or other SDKs.

See the [Google Privacy Policy](https://policies.google.com/privacy) and
[Google Maps iOS privacy information](https://developers.google.com/maps/documentation/ios-sdk/apple-privacy-policy).

> Before publication: confirm the contractual Google processing entity, countries, data items,
> retention and applicable overseas-transfer notices. Do not assume there are no overseas transfers.

### 1-6. AdMob advertising — pre-launch draft

> **Pre-publication check:** As of 2026-11-18 this is preparatory wording, not confirmation that the
> SDK, consent screens, contract or data flows have been verified. Do not publish or activate live ads
> until human legal review and resolution of the outstanding items below.

We are preparing banners and user-initiated rewarded ads through Google AdMob (Google Mobile Ads
SDK). Not selling game-server location data does not mean an advertising SDK processes no data.
Location and journal measurement consent do not substitute for advertising choices.

**Entities, data and purposes**

Google provides the advertising service. Confirm the actual receiving legal entity, contact details
and each party's role against the contract. Google's controller-to-controller terms do not alone
settle whether the processing is entrustment, third-party provision or direct collection under Korean
law. Additional mediation partners, SDKs and data require separate review and disclosure.

Depending on version, permissions and configuration, processing may include advertising identifiers
(iOS IDFA, Android advertising ID), other device/app identifiers, IP-derived approximate location,
ad views, clicks, video interactions, diagnostics, crashes and performance information. Purposes
include ad delivery, measurement, analytics, improvement and fraud prevention. Identifiers are not
assumed anonymous or non-personal. IDFA access depends on ATT permission. This draft does not
authorize sending boss GPS to advertising providers; IP-derived location differs from precise GPS.

**Choices and withdrawal**

- Planned app path: Settings → Privacy → Advertising privacy settings. **Pre-publication check:**
  verify the actual labels, UMP consent/options screens and subsequent request behavior; this path
  is not claimed to be implemented yet.
- iOS: Settings → Privacy & Security → Tracking → this app, then disable tracking. Apple's own
  Personalized Ads control is separate from app ATT permission.
- Android: Settings → Privacy → Ads → Delete advertising ID. Names and availability vary; search
  settings for advertising ID and consult device help. Resetting an ID is not deletion or withdrawal.
- Advertising consent, OS tracking permission, advertising ID controls and Google account ad
  settings are distinct. Declining does not necessarily stop all ads or processing or erase data
  already sent. Non-personalized/limited ads are not assumed to collect no data.
- Implement without making tracking permission a condition of gameplay or rewards. Distinguish
  rewarded-video viewing requirements from privacy choices; verify unavailable-ad messaging before publication.

**Overseas transfers, retention and rights**

| Item to finalize before publication | Outstanding verification |
|---|---|
| Recipient and contact | Actual Google contracting/receiving entity and any additional ad providers |
| Countries | Actual processing/storage countries; do not assume US-only or no overseas transfer |
| Data and purposes | Reconcile the above categories with the actual build, configuration and contract |
| Timing, method and legal basis | Actual SDK initialization/request/display transmissions, transport and applicable basis |
| Refusal and consequences | Scope of app/OS controls and section 9 enquiries; ads/features available after refusal |
| Retention | Provider-specific periods/deletion procedures and Operator reward-verification/consent record periods |

Google's general retention guidance describes differing purposes and periods, not one universal
AdMob period. Deleting a game account is not a promise to erase Google's records. Direct deletion
or processing-stop enquiries to section 9 and Google's privacy rights channels, distinguishing
Operator-controlled data from provider-controlled data. Finalize SSV reward transaction identifiers,
user linkage and retention before implementing that integration.

**Age and consistent disclosure**

The under-14 registration restriction in section 10 does not establish that the game is not
child-directed for advertising purposes. Review content, audience, countries, store ratings and
actual user flows before configuring child-directed treatment, under-age-of-consent treatment and
ad content rating. Verify regional messages and both UMP and ads SDK settings. Reconcile the actual
build with App Store privacy and Google Play Data safety disclosures before activation.

Official references checked 2026-11-18: [iOS SDK disclosure](https://developers.google.com/admob/unity/privacy/data-disclosure),
[Android SDK disclosure](https://developers.google.com/admob/unity/privacy/play-data-disclosure),
[UMP choices](https://developers.google.com/admob/unity/privacy),
[Apple tracking controls](https://support.apple.com/en-us/102420),
[Google advertising ID controls](https://policies.google.com/technologies/ads?hl=en),
[Google retention](https://policies.google.com/technologies/retention),
[Google advertising terms](https://business.safety.google/adscontrollerterms/),
[Age-related ad settings](https://developers.google.com/admob/unity/targeting),
[Google Privacy Policy](https://policies.google.com/privacy).

## 2. Handling of location information (Act on the Protection and Use of Location Information)

**Consent to location information is obtained separately from consent to personal
information.** The details follow the Location-Based Services Terms.

### 2-1. What is handled

Game-server location uses are described below; map SDK processing is described separately in 1-5.

**(1) Placing monsters and strongholds — only a cell identifier is sent**

- The device determines the location and then **does not send the coordinates to the
  server.** It converts them into a **cell identifier (hash)** representing an area of fixed
  size, and sends only that.
- The server links this cell identifier to the account in order to record stronghold
  contribution and similar.

Even though coordinates are not transmitted, because the cell identifier is linked to an
account the Operator **treats it as personal location information** and protects it
accordingly.

**(2) Showing nearby users — coordinates are sent, and are visible to other users**

This feature is **optional and operates only where separate consent has been given.** All
other features of the game remain available without it.

| What is sent | Description |
| --- | --- |
| Latitude and longitude | **rounded** to roughly 2 m before being sent |
| Facing direction | the horizontal bearing only. Vertical angle is not sent |
| Display name and weapon in use | account information, not location information |

- The current position is stored in an account-linked Redis record. In the corrected
  version the online record expires **at most 60 seconds after the last announcement**.
  No movement-history table is created. **Pre-publication check:** the previous version
  could retain coordinates; retention and deletion of Redis persistence files and backups
  must be confirmed separately. Do not claim memory-only storage or complete physical
  deletion within 60 seconds. Do not publish this draft before deploying the correction
  and finalizing the retention policy.
- Turning the feature off in the in-game settings **stops both sending and receiving**.

### 2-2. Records of use and provision

Under Article 16(2) of the Act on the Protection and Use of Location Information, the
Operator automatically records and preserves the fact of use and provision of personal
location information, and retains those records for **at least six months**.

### 2-3. Provision to third parties

The Operator does not sell personal location information managed by the game server for advertising
or marketing. See 1-5 separately for external SDK processing during map display.

Where the user has consented to **(2) Showing nearby users** in 2-1, information is
provided to **other users** as follows.

| Item | Content |
| --- | --- |
| Recipient | **other users** nearby (unspecified) |
| Purpose | to show each other's characters on the game screen |
| Items provided | rounded latitude and longitude, facing direction, display name, weapon in use |
| Scope | limited to users within a radius determined by the server |
| Retention and use period | Corrected online record: **at most 60 seconds after the last announcement**. Persistence-file and backup retention must be confirmed before publication |

This consent **may be refused**, and refusing it or later withdrawing it leaves all other
features of the game available.

### 2-4. Withdrawal of consent

A user may withdraw location access at any time in the operating system settings of their
device. After withdrawal, features that use location (placement of nearby monsters,
strongholds) do not operate, while the remaining features continue to be available.

## 3. Purposes of processing

| Purpose | Items relied on |
|---|---|
| Identifying the member, preventing duplicate accounts | Apple unique identifier |
| Saving game progress and restoring it on a new device | game progress records |
| Keeping the user signed in | device identifier |
| Placing content in surrounding space, stronghold features | location information (cell identifier) |
| Preventing abuse and responding to incidents | access time, device identifier |
| Announcements and responding to enquiries | email address |
| Optional journal improvement and return-visit analysis | account identifier, UTC visit dates, first visit date |
| Applying and confirming measurement choice | choice, notice version, change time |

Game-function processing is distinct from the planned advertising SDK. Advertising, measurement,
personalization choices and unresolved items are described in **1-6**. This draft neither grants
blanket tracking permission nor promises that no advertising data is collected.

## 4. Retention and use period

- As a rule, personal information is **destroyed without delay when the member withdraws.**
- Journal measurement uses the shorter retention and withdrawal rules in 1-4. General post-account-deletion
  retention of service consent records does not apply to journal measurement preferences.
- Advertising-provider and future reward-verification retention require the separate checks in 1-6.
- The following are exceptions.

| Subject | Period | Basis |
|---|---|---|
| Records confirming use and provision of personal location information | 6 months | Location Information Act art. 16(2) |
| Records of the fact that consent was obtained | **1 year** after withdrawal | burden of proof under the Personal Information Protection Act |
| Records of payment and purchase | **5 years** | Act on Consumer Protection in Electronic Commerce art. 6 |
| Records needed to investigate abuse | until the investigation ends | Terms of Service |

> **Payment and purchase records do not currently exist.** The Service has no paid
> transactions yet. The five years above applies only once paid sales begin.

The above Operator-controlled records are destroyed without delay after their retention period.
These account-deletion timelines do not automatically apply to external advertising providers in
1-6; finalize their scope separately before publication.

## 5. Provision to third parties

Information the Operator provides to other users is described below. Information may also be required
by an investigative agency through lawful process. See 1-5 for Maps and 1-6 for advertising
provider processing and unresolved legal roles.

Where separate consent has been given to "Showing nearby
users", then while that feature is on, the rounded position, facing direction, display name
and weapon in use are provided to other nearby users. The recipient, purpose, items and
period are set out in **2-3 (Provision to third parties)**. This consent may be refused or
withdrawn at any time, and all other features remain available.

## 6. Entrustment of processing

| Trustee | Work | Storage location |
|---|---|---|
| Amazon Web Services | operation of servers and databases | Republic of Korea (Seoul region) |

The Operator's game server and database are stored in Korea. This does not imply that processing by
Google Maps or other external providers is confined to Korea. See 1-5 for Maps and 1-6 for ads;
AdMob has not been added to the table as a confirmed entrusted processor.

In order to use Apple's sign-in feature, the Operator's server downloads Apple's public keys
and performs verification; **no personal information of the user is sent to Apple** in that
process.

## 7. Destruction procedure and method

Personal information is destroyed without delay once the retention period expires or the
purpose of processing is achieved. Electronic files are deleted by a method that makes
recovery impossible.

## 8. Users' rights and how to exercise them

A user may at any time request:

- access to their personal information
- correction of errors
- deletion
- suspension of processing

**Account deletion can be done directly in the app** (Settings → Account → Delete account).
Deleting an account deletes Operator-controlled game progress and related records and **cannot be
undone.** The exceptions in section 4 and the external-provider deletion scope in 1-6 require separate consideration.

Other requests are received at the contact in section 9 below, and the Operator acts on them
without delay.

## 9. Personal information protection officer

| | |
|---|---|
| Officer | Kim Yongchul |
| Contact | privacy@banggusukgames.com |

To report or seek advice about an infringement of personal information, the following Korean
bodies may be contacted.

- Personal Information Infringement Report Centre (privacy.kisa.or.kr / 118)
- Personal Information Dispute Mediation Committee (kopico.go.kr / 1833-6972)
- Supreme Prosecutors' Office, Cyber Investigation Division (spo.go.kr / 1301)
- National Police Agency, Cyber Investigation Bureau (ecrm.police.go.kr / 182)

## 10. Children under 14

**This Service does not allow children under 14 years of age to sign up.** The Operator does
not collect the personal information of children under 14, and destroys it without delay if
it is found to have been collected.

## 11. Security measures

- All communication is encrypted (HTTPS).
- Sign-in tokens are stored only as a **hash**; the original is not stored.
- Monster and stronghold location is converted to a **cell identifier**. Nearby-user and map SDK
  coordinate processing follows 2-1 and 1-5 respectively.
- Server access is restricted to designated administrators.

## 12. Changes to this policy

Changes to this policy are announced in the app **7 days** before they take effect. Changes
that materially affect users' rights are announced **30 days** in advance, and consent is
obtained again where necessary.

---

- Date of notice: {{운영배포일}}
- Effective date: {{운영배포일}}
