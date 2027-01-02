---
title: "wayland_zwp_text_input_v3_content_hint(3)"
name: "wayland_zwp_text_input_v3_content_hint"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wayland_zwp_text_input_v3_content_hint/"
description: "wayland::zwp_text_input_v3_content_hint – content hint"
---

<p>wayland::zwp_text_input_v3_content_hint – content hint</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wayland-client-protocol-unstable.hpp&gt;</code></pre><h3>Static Public Attributes</h3><p>static const wayland::detail::bitfield&lt; 10, 28 &gt; none {0x0} no special behavior static const wayland::detail::bitfield&lt; 10, 28 &gt; completion {0x1} suggest word completions static const wayland::detail::bitfield&lt; 10, 28 &gt; spellcheck {0x2} suggest word corrections static const wayland::detail::bitfield&lt; 10, 28 &gt; auto_capitalization {0x4} switch to uppercase letters at the start of a sentence static const wayland::detail::bitfield&lt; 10, 28 &gt; lowercase {0x8} prefer lowercase letters static const wayland::detail::bitfield&lt; 10, 28 &gt; uppercase {0x10} prefer uppercase letters static const wayland::detail::bitfield&lt; 10, 28 &gt; titlecase {0x20} prefer casing for titles and headings (can be language dependent) static const wayland::detail::bitfield&lt; 10, 28 &gt; hidden_text {0x40} characters should be hidden static const wayland::detail::bitfield&lt; 10, 28 &gt; sensitive_data {0x80} typed text should not be stored static const wayland::detail::bitfield&lt; 10, 28 &gt; latin {0x100} just Latin characters should be entered static const wayland::detail::bitfield&lt; 10, 28 &gt; multiline {0x200} the text input is multiline</p><h2>Detailed Description</h2>
<p>content hint</p>
<p>Content hint is a bitmask to allow to modify the behavior of the text input.</p>
<p>Definition at line <b>6550</b> of file <b>wayland-client-protocol-unstable.hpp</b>.</p> <h2>Member Data Documentation</h2> <h3>const bitfield&lt; 10, 28 &gt; zwp_text_input_v3_content_hint::auto_capitalization {0x4} [static]</h3>
<p>switch to uppercase letters at the start of a sentence</p>
<p>Definition at line <b>6563</b> of file <b>wayland-client-protocol-unstable.hpp</b>.</p> <h3>const bitfield&lt; 10, 28 &gt; zwp_text_input_v3_content_hint::completion {0x1} [static]</h3>
<p>suggest word completions</p>
<p>Definition at line <b>6559</b> of file <b>wayland-client-protocol-unstable.hpp</b>.</p> <h3>const bitfield&lt; 10, 28 &gt; zwp_text_input_v3_content_hint::hidden_text {0x40} [static]</h3>
<p>characters should be hidden</p>
<p>Definition at line <b>6571</b> of file <b>wayland-client-protocol-unstable.hpp</b>.</p> <h3>const bitfield&lt; 10, 28 &gt; zwp_text_input_v3_content_hint::latin {0x100} [static]</h3>
<p>just Latin characters should be entered</p>
<p>Definition at line <b>6575</b> of file <b>wayland-client-protocol-unstable.hpp</b>.</p> <h3>const bitfield&lt; 10, 28 &gt; zwp_text_input_v3_content_hint::lowercase {0x8} [static]</h3>
<p>prefer lowercase letters</p>
<p>Definition at line <b>6565</b> of file <b>wayland-client-protocol-unstable.hpp</b>.</p> <h3>const bitfield&lt; 10, 28 &gt; zwp_text_input_v3_content_hint::multiline {0x200} [static]</h3>
<p>the text input is multiline</p>
<p>Definition at line <b>6577</b> of file <b>wayland-client-protocol-unstable.hpp</b>.</p> <h3>const bitfield&lt; 10, 28 &gt; zwp_text_input_v3_content_hint::none {0x0} [static]</h3>
<p>no special behavior</p>
<p>Definition at line <b>6557</b> of file <b>wayland-client-protocol-unstable.hpp</b>.</p> <h3>const bitfield&lt; 10, 28 &gt; zwp_text_input_v3_content_hint::sensitive_data {0x80} [static]</h3>
<p>typed text should not be stored</p>
<p>Definition at line <b>6573</b> of file <b>wayland-client-protocol-unstable.hpp</b>.</p> <h3>const bitfield&lt; 10, 28 &gt; zwp_text_input_v3_content_hint::spellcheck {0x2} [static]</h3>
<p>suggest word corrections</p>
<p>Definition at line <b>6561</b> of file <b>wayland-client-protocol-unstable.hpp</b>.</p> <h3>const bitfield&lt; 10, 28 &gt; zwp_text_input_v3_content_hint::titlecase {0x20} [static]</h3>
<p>prefer casing for titles and headings (can be language dependent)</p>
<p>Definition at line <b>6569</b> of file <b>wayland-client-protocol-unstable.hpp</b>.</p> <h3>const bitfield&lt; 10, 28 &gt; zwp_text_input_v3_content_hint::uppercase {0x10} [static]</h3>
<p>prefer uppercase letters</p>
<p>Definition at line <b>6567</b> of file <b>wayland-client-protocol-unstable.hpp</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for Wayland++ from the source code.</p>
