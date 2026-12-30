# Meaning-first editing cases

Use these as patterns, not as stock phrases. All examples are fictional editing exercises, not verified external facts. Never introduce facts from these examples into another source.

## Scientific, engineering and academic

Source: The proposed robotic car is capable of controlling the gripper when an object is detected within a range of 8–12 cm. However, the navigation remains manually controlled through right-hand gestures.
Good: The proposed robotic car can control the gripper when an object is detected within 8–12 cm. However, navigation remains manually controlled through right-hand gestures.
Bad: The robotic car automatically drives towards objects and picks them up at 10 cm. (Adds navigation autonomy, a new action and an exact value.)

Source: The results indicate that the median filter may reduce measurement noise under the tested conditions.
Good: The results indicate that the median filter may reduce measurement noise under the tested conditions.
Bad: The median filter reduces measurement noise. (Removes uncertainty and test scope.)

Source: A 2024 study reported an association between higher sampling rates and lower response times [7]; however, the relationship was not statistically significant.
Good: A 2024 study reported an association between higher sampling rates and shorter response times [7], but the relationship was not statistically significant.
Bad: Higher sampling rates significantly reduce response times [7]. (Changes attribution, causality and significance.)

Source: The ESP32 transmits the data using ESP-NOW, while the TB6612FNG motor driver controls two 6 V DC motors.
Good: The ESP32 transmits data via ESP-NOW, while the TB6612FNG motor driver controls two 6 V DC motors.
Bad: The ESP32 controls both 6 V motors directly over Wi-Fi. (Wrong technical architecture.)

Source: The proposed monitoring system estimates the energy consumption of guest rooms. Actual sensor validation has not yet been performed.
Good: The proposed monitoring system estimates energy consumption in guest rooms. It has not yet been validated with actual sensors.
Bad: The system accurately monitors guest rooms in real time. (Invents accuracy and physical deployment.)

Source: The velocity (v) was calculated using v = r(ωR + ωL)/2, where r = 0.09 m.
Good: The velocity (v) was calculated using v = r(ωR + ωL)/2, where r = 0.09 m.
Bad: The velocity was estimated using v = r(ωR − ωL)/2. (Changes the equation and removes a value.)
Leave precise formulas untouched unless explicitly asked to fix them; distinguish notation from prose.

## Business, claims and attribution

Source: The company plans to launch two pilots in 2027, subject to funding and regulatory approval.
Good: The company plans to launch two pilots in 2027, subject to funding and regulatory approval.
Bad: Two pilots will launch in 2027. (Changes a conditional plan into a commitment.)

Source: The report states that the approach could potentially help to reduce operational costs.
Good: The report states that the approach could help reduce operational costs.
Bad: The approach reduces operational costs. (Changes both attribution and certainty.)

Source: Several industry observers consider the technology promising.
Good: Several industry observers consider the technology promising.
Bad: A 2025 survey found strong industry demand for the technology. (Invents a survey and replaces an opinion with a market finding.)
If vague attribution matters, retain it and flag it as vague; do not fabricate a named source.

Source: The project makes a crucial contribution by providing a low-cost method for estimating distance in indoor environments.
Good: The project makes a crucial contribution by providing a low-cost way to estimate distance indoors.
Bad: The project provides a method for distance estimation. (Drops the asserted importance, cost and environment.)

## Format and voice

Slide source:
- Simulation-based assessment of guest-room energy use.
- Estimated costs with no physical sensors.
- Future validation using real smart meters.

Good:
- Assessment of guest-room energy use through simulation.
- Estimated costs without physical sensors.
- Future validation with real smart meters.

Keep each bullet distinct; do not add features, merge slides or replace a planned task with a completed one. Keep supplied headers and citations in their relevant slide/bullet.

Email source: I am writing to ask if you would be able to provide access to the paper by Friday if possible.
Good: Could you please provide access to the paper by Friday, if possible?
Bad: Please send me the paper by Friday. (Changes an access request and removes flexibility.)

Casual source: I was thinking that the idea is actually quite good but I'm not fully convinced yet.
Good: I was thinking that the idea is actually quite good, but I'm not fully convinced yet.
Bad: I love the idea. (Changes stance.)

Quotation source: The supervisor described the method as “promising but untested” (Rao, 2025).
Good: The supervisor described the method as “promising but untested” (Rao, 2025).
Bad: The supervisor described the method as promising (Rao, 2025). (Truncates the quotation and removes its caveat.)

## What not to change

- Technical hyphenation: semi-autonomous, closed-loop, real-time (as an adjective), end-to-end, pick-and-place, low-cost. Keep correct grammar and the author's notation.
- Legitimate lists of three, passive verbs, em dashes, headings, professional vocabulary, exact quotations and meaningful transition words are not faults merely because they appear frequently.
- Keep precision: 0.360 m/s is not necessarily interchangeable with 0.36 m/s in a measurement report.
- A 5% increase is not a five-percentage-point increase; a relative change is not an absolute change.
- "<", "≤", ">", "≥", "not", "only", "unless", "at least" and "up to" affect logic. Never swap them casually.
- Do not remove dates, source limitations or caveats just because they appear awkward.
- Distinguish "can" (capability or possibility), "may" (possibility or permission), "should" (recommendation), "must" (requirement), and "will" (expectation or commitment).

## Information preservation under pressure

Source: The classifier achieved a mean accuracy of 92.4% across 18 volunteers, but we excluded three incomplete recordings. The experiment did not test the classifier outdoors.
Good: The classifier achieved a mean accuracy of 92.4% across 18 volunteers, but we excluded three incomplete recordings. We did not test the classifier outdoors.
Bad: The classifier achieved 92.4% accuracy across 15 volunteers and performed well outdoors. (Assumes exclusions equal volunteers, removes mean and invents a setting.)

Source: The control signal is sent when the object is at least 8 cm away and no more than 12 cm away, unless the gripper is already closed.
Good: The control signal is sent when the object is at least 8 cm but no more than 12 cm away, unless the gripper is already closed.
Bad: The gripper closes when an object is within 12 cm. (Drops lower bound, exception and changes command to action.)

Source: While the proposed architecture may reduce latency, the latency results reported by Singh (2024) relate only to direct transmission, not multi-hop communication.
Good: The proposed architecture may reduce latency, but the latency results reported by Singh (2024) relate only to direct transmission, not multi-hop communication.
Bad: Singh (2024) proved that the architecture reduces latency for multi-hop communication. (Changes source, modality, scope and polarity.)

Source: The right glove controls navigation and the left glove controls the gripper. Both use the same ESP32 model but communicate with a separate receiver.
Good: The right glove controls navigation, while the left controls the gripper. Both use the same ESP32 model but communicate with a separate receiver.
Bad: Each glove uses the same ESP32 to control navigation and gripping. (Changes assignment and architecture.)

Source: A hall-effect sensor is positioned near the rotating shaft. It estimates the angular velocity rather than measuring the wheel's linear velocity directly.
Good: A hall-effect sensor is positioned near the rotating shaft. It estimates angular velocity rather than directly measuring the wheel’s linear velocity.
Bad: A sensor measures wheel speed. (Loses type, location, estimate, angular/linear distinction and negation.)

Source: I still remember the gearbox sounding like a spoon rattling in a cup when we drove over the test seam.
Good: I still remember how the gearbox sounded like a spoon rattling in a cup when we drove over the test seam.
Bad: The gearbox made some noise during testing. (Deletes distinctive imagery, viewpoint and the exact condition.)

Source: A company representative said the equipment was “not yet suitable for outdoor use” (Patel, 2025).
Good: A company representative said the equipment was “not yet suitable for outdoor use” (Patel, 2025).
Bad: The equipment is unsuitable for outdoor use (Patel, 2025). (Drops speaker and temporary qualification and rewrites quotation.)

Source: We plan to deploy 12 units in June if funding is approved; four prototypes were assembled in March.
Good: We plan to deploy 12 units in June if funding is approved; four prototypes were assembled in March.
Bad: We will deploy 12 units in June after assembling four prototypes. (Removes conditional funding and month of assembly.)

Source: The report notes that a 5% rise in demand may have contributed to longer service times, alongside staffing shortages.
Good: The report notes that a 5% increase in demand may have contributed to longer service times, alongside staffing shortages.
Bad: A five-percentage-point rise in demand caused service delays. (Changes quantity, certainty, attribution and omits another factor.)

## Format-specific verification

- For a paper, preserve terminology and definitions, section order, thesis, method, controls, participants, significance, confidence intervals, limitations, citation position, equation numbers and appendices. Do not rewrite an abstract like a marketing headline.
- For a technical report, preserve architecture, exact interface names, sequence, constraints, states, results and units. Do not interchange simulation and real validation, capability and implementation, target and measured result.
- For slides, retain slide count and every required bullet, heading, figure caption, citation and number unless the user explicitly authorises structural compression. Avoid turning a measured conclusion into a slogan.
- For an email, preserve sender, recipient, request, deadline, conditions, relationship and level of politeness. Leave essential placeholders if information is missing. Do not promise or apologise on the writer's behalf unless already stated.
- For source text written in a particular voice, preserve unusual concrete details, deliberate imagery and the original first-person viewpoint. Never use a style sample to introduce a new event.
- For prose in a file, do not rewrite non-prose (markup syntax, code, links, formulas, names and data). Read all sections and compare each changed unit against the same original unit, not a prior edited version.

## Review workflow example

For a source clause “The system may recognise a pinch gesture only if the force exceeds 0.8 N [12]”, the coverage record is: system; recognition of pinch; possibility not guarantee; only condition; force strictly greater than 0.8 N; reference [12]. “The system can detect pinch gestures at 0.8 N” fails possibility/threshold/reference checks even if it sounds smoother. Use the original clause if a faithful edit is not apparent.

## Sentence-locked check

Source: Motor A reached 500 rpm [4]. Motor B reached 550 rpm [5].
Good: Motor A reached 500 rpm [4]. Motor B reached 550 rpm [5].
Bad: Motor A reached 550 rpm [5]. Motor B reached 500 rpm [4]. (All the same document-level literals survive, but their sentence-level binding changes.)

Source: The test was conducted indoors. The device was not evaluated outdoors.
Good: The test was conducted indoors. The device was not evaluated outdoors.
Bad: The device was tested indoors, not outdoors. (One-to-one sentence boundaries are lost. The second original sentence states an evaluation limitation, not necessarily only where the test took place.)

Source: I asked whether Jeremy could send the draft. I did not ask him to send the final version.
Good: I asked if Jeremy could send the draft. I did not ask him to send the final version.
Bad: I asked Jeremy to send the draft, not the final version. (Converts an enquiry into a request and merges independent propositions.)

When unsure about a phrase, keep the source sentence rather than choosing a plausible interpretation. If a source contains already-natural text, an unchanged output can be correct.

## Natural phrasing without role or intensity drift

Source: The right glove is responsible for controlling the navigation of the vehicle, while the left glove is responsible for controlling the gripper.
Good: The right glove controls the vehicle's navigation, while the left glove controls the gripper.
Bad: The left glove controls the vehicle's navigation, while the right glove controls the gripper. (Same words in different roles; a literal-count check alone can miss this.)

Source: In order to carry out the second test, twelve volunteers operated the prototype with a complementary filter enabled.
Good: To carry out the second test, twelve volunteers operated the prototype with a complementary filter enabled.
Bad: To carry out the third test, two volunteers operated the prototype with a filter enabled. (Changes order, sample count and technical specificity.)

Source: The experimental results indicate that the controller is capable of reducing oscillations during forward movement, but the controller was not tested during reverse movement.
Good: The experimental results indicate that the controller can reduce oscillations during forward movement, but it was not tested during reverse movement.
Bad: The results demonstrate that the controller reduces oscillations in both directions. (Strengthens the finding and invents reverse-motion validation.)

Source: The right motor received the higher duty cycle and the left motor received the lower duty cycle.
Good: The right motor received the higher duty cycle, while the left motor received the lower duty cycle.
Bad: The left motor received the higher duty cycle and the right motor received the lower duty cycle. (Preserves token counts but swaps which motor receives which value.)

Source: The use of a complementary filter plays a crucial role in improving the stability of the tilt estimate.
Good: A complementary filter plays a crucial role in improving the stability of the tilt estimate.
Bad: The filter helps improve stability. (Loses the specific filter, the asserted importance and the object of the estimate.)

Source: Due to the fact that no physical sensors were used, the simulated system only estimates energy consumption.
Good: Because no physical sensors were used, the simulated system only estimates energy consumption.
Bad: The system monitors energy consumption. (Drops cause, simulation state and estimation limitation.)

For technical source text, compile a source-specific protected phrase list containing names, acronyms, defined multiword terms, and precise role or measurement labels. Pass it to the literal checker, then manually verify which actor carries out each action. Do not assume token counts establish these relationships.

## Beta.2: paragraph and heading edits

**Original:** The system records energy use. The system also reports voltage anomalies.

**Academic or Presentation:** The system records energy use and reports voltage anomalies.

**Strict:** The system records energy use. It also reports voltage anomalies.

Both preserve the two functions; only grouped modes permit the merge. Do not add real-time monitoring, automation, or achieved savings unless stated.

**Original:** WHAT PIXXEL BUILDING

**Edited:** WHAT PIXXEL IS BUILDING

A grammar correction should not add a technical identifier. An explicitly protected term remains checked.

**Meaning drift:** “Motor supplied with 5 V; sensor supplied with 3 V” must never become “Motor supplied with 3 V; sensor supplied with 5 V.” Passive clauses, modality and temporal links require contextual review even when every literal survives.
