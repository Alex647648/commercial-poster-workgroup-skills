# Product identity protocol for one-pass surreal posters

## Why text-only product descriptions drift

A phrase such as “olive handheld training remote with four buttons” preserves the category, not the SKU. An image model may replace the display, redraw button icons, alter the top silhouette, or omit a receiver light while keeping the poster attractive. A prior generated poster is a poor correction reference because its invented details can be copied forward. Use a clean, authorized product photograph as the primary identity anchor.

## Build the identity contract

Record only features actually visible in the canonical image. In order of importance:

1. **Signature silhouette:** outline, top protrusions, body proportions, and the relationship of separate components.
2. **Front-face topology:** display position and shape; button count, grid and order; dials, switches and ports; characteristic grooves or seams.
3. **Materials and colors:** casing, trim, display, straps and any bright accent light.
4. **Paired components:** receiver geometry and where it mounts on the collar; strap material and pattern; number of receivers/remotes in the SKU.
5. **Marks:** only confirmed brand marks and labels. If tiny labels cannot be held accurately, ask for an unlettered but structurally correct face rather than plausible new words.

Classify each as **hard lock** (a mismatch changes product identity), **soft lock** (lighting or minor reflection may vary), or **unknown** (do not invent). A SKU or page claim is a separate fact contract, not inferred from a picture.

## Design around the anchor

Choose a camera angle that exposes the identity features needed for review. A front or mild three-quarter view usually protects control layout better than a steep angle. Keep the product in meaningful contact with the story: in a hand, on a collar, at the action hinge, or in another physically plausible role. Give it enough image area for the screen, buttons, and receiver to be inspected, but let the dramatic event remain the first read.

The product may coexist with giant typography, dynamic dogs, water, light, graphic planes or abstract force. Do not make one fixed material metaphor mandatory. Put the exact copy and its spatial hierarchy into the same generation prompt as the product reference. A prompt should explicitly say: **reference image = product identity only; new image = complete designed ad; preserve the hard-lock features; no extra labels or substitute model.**

### Resolve small-part drift without flattening the poster

If the full-kit reference preserves the main device but a smaller component keeps drifting, make an enlarged **reference crop** of that exact component and supply it alongside the full-kit image when the service supports multiple image references. This is preparation of the identity reference, not post-production on the ad. Keep both crops clean: avoid including a slice of another device or accidental labels. Name the feature geometrically in the prompt (for example, “an upright light bar along the receiver's left outer edge”) and give the component enough area in the scene to be inspected. Adjust camera angle and dog pose so the feature is visible. Preserve the original scene idea, headline, and hierarchy while regenerating the entire poster in one pass.

A component-only poster may use the component crop as its primary reference. Do not paste the crop into a finished poster. If a model repeatedly rotates or relocates a hard-lock feature, select a camera angle where the canonical orientation is unambiguous; otherwise mark the ad as a concept visual with the specific difference stated.

When a dog-worn receiver is too small for the generator to hold its geometry, stage the receiver as a prominent foreground object with its collar loop while the dog carries the action in the middle distance. Keep the remote and receiver physically coherent as a kit and preserve the typographic event, so this remains an ad rather than a plain catalog layout. In multi-dog concepts, show the receiver count for the advertised variant.

Copy instructions can themselves leak into the image. Give the model the intended words without nearby meta-words such as “EXACTLY” that could be mistaken for headline text. Inspect punctuation, duplicated words, line breaks, and every accidental extra word at full and phone size; a one-word leak fails the finished-poster gate and requires whole-image regeneration or selection of another complete image.

## Review and iteration

Review each output in three passes:

- **Full-frame:** one-second topic, protagonist, headline pivot, product role, and evidence line.
- **Phone-size:** headline sequence, product category, distinct layout within the series.
- **Close crop against the canonical image:** silhouette, dial/top, display, button grid, receiver, strap and any brand marks.

Mark as hard fail: wrong device class; changed control count/layout; invented screen or button words that imply a different feature; missing/extra receiver; incorrect collar attachment; or a false SKU/claim. Mark as soft variation: plausible light, shadow, perspective, minor color shift from the scene. Regenerate the *whole poster* with one focused correction at a time; do not patch type or device over the image. Preserve successful layout and action in the correction prompt.

If the model repeatedly fails a hard lock, prefer a new camera angle or an image-edit workflow that still renders the whole poster coherently from the reference and is authorized by the user. Otherwise deliver it as an exploratory concept with the mismatch disclosed, not as an exact product ad.
