---
title: "wayland_zwp_text_input_v1_content_hint(3)"
name: "wayland_zwp_text_input_v1_content_hint"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wayland_zwp_text_input_v1_content_hint/"
description: "wayland::zwp_text_input_v1_content_hint – content hint"
---

<p>wayland::zwp_text_input_v1_content_hint – content hint</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wayland-client-protocol-unstable.hpp&gt;</code></pre><h3>Static Public Attributes</h3><p>static const wayland::detail::bitfield&lt; 10, 23 &gt; none {0x0} no special behaviour static const wayland::detail::bitfield&lt; 10, 23 &gt; _default {0x7} auto completion, correction and capitalization static const wayland::detail::bitfield&lt; 10, 23 &gt; password {0xc0} hidden and sensitive text static const wayland::detail::bitfield&lt; 10, 23 &gt; auto_completion {0x1} suggest word completions static const wayland::detail::bitfield&lt; 10, 23 &gt; auto_correction {0x2} suggest word corrections static const wayland::detail::bitfield&lt; 10, 23 &gt; auto_capitalization {0x4} switch to uppercase letters at the start of a sentence static const wayland::detail::bitfield&lt; 10, 23 &gt; lowercase {0x8} prefer lowercase letters static const wayland::detail::bitfield&lt; 10, 23 &gt; uppercase {0x10} prefer uppercase letters static const wayland::detail::bitfield&lt; 10, 23 &gt; titlecase {0x20} prefer casing for titles and headings (can be language dependent) static const wayland::detail::bitfield&lt; 10, 23 &gt; hidden_text {0x40} characters should be hidden static const wayland::detail::bitfield&lt; 10, 23 &gt; sensitive_data {0x80} typed text should not be stored static const wayland::detail::bitfield&lt; 10, 23 &gt; latin {0x100} just latin characters should be entered static const wayland::detail::bitfield&lt; 10, 23 &gt; multiline {0x200} the text input is multiline</p><h2>Detailed Description</h2>
<p>content hint</p>
<p>Content hint is a bitmask to allow to modify the behavior of the text input.</p>
<p>Definition at line <b>5990</b> of file <b>wayland-client-protocol-unstable.hpp</b>.</p> <h2>Member Data Documentation</h2> <h3>const bitfield&lt; 10, 23 &gt; zwp_text_input_v1_content_hint::_default {0x7} [static]</h3>
<p>auto completion, correction and capitalization</p>
<p>Definition at line <b>5999</b> of file <b>wayland-client-protocol-unstable.hpp</b>.</p> <h3>const bitfield&lt; 10, 23 &gt; zwp_text_input_v1_content_hint::auto_capitalization {0x4} [static]</h3>
<p>switch to uppercase letters at the start of a sentence</p>
<p>Definition at line <b>6007</b> of file <b>wayland-client-protocol-unstable.hpp</b>.</p> <h3>const bitfield&lt; 10, 23 &gt; zwp_text_input_v1_content_hint::auto_completion {0x1} [static]</h3>
<p>suggest word completions</p>
<p>Definition at line <b>6003</b> of file <b>wayland-client-protocol-unstable.hpp</b>.</p> <h3>const bitfield&lt; 10, 23 &gt; zwp_text_input_v1_content_hint::auto_correction {0x2} [static]</h3>
<p>suggest word corrections</p>
<p>Definition at line <b>6005</b> of file <b>wayland-client-protocol-unstable.hpp</b>.</p> <h3>const bitfield&lt; 10, 23 &gt; zwp_text_input_v1_content_hint::hidden_text {0x40} [static]</h3>
<p>characters should be hidden</p>
<p>Definition at line <b>6015</b> of file <b>wayland-client-protocol-unstable.hpp</b>.</p> <h3>const bitfield&lt; 10, 23 &gt; zwp_text_input_v1_content_hint::latin {0x100} [static]</h3>
<p>just latin characters should be entered</p>
<p>Definition at line <b>6019</b> of file <b>wayland-client-protocol-unstable.hpp</b>.</p> <h3>const bitfield&lt; 10, 23 &gt; zwp_text_input_v1_content_hint::lowercase {0x8} [static]</h3>
<p>prefer lowercase letters</p>
<p>Definition at line <b>6009</b> of file <b>wayland-client-protocol-unstable.hpp</b>.</p> <h3>const bitfield&lt; 10, 23 &gt; zwp_text_input_v1_content_hint::multiline {0x200} [static]</h3>
<p>the text input is multiline</p>
<p>Definition at line <b>6021</b> of file <b>wayland-client-protocol-unstable.hpp</b>.</p> <h3>const bitfield&lt; 10, 23 &gt; zwp_text_input_v1_content_hint::none {0x0} [static]</h3>
<p>no special behaviour</p>
<p>Definition at line <b>5997</b> of file <b>wayland-client-protocol-unstable.hpp</b>.</p> <h3>const bitfield&lt; 10, 23 &gt; zwp_text_input_v1_content_hint::password {0xc0} [static]</h3>
<p>hidden and sensitive text</p>
<p>Definition at line <b>6001</b> of file <b>wayland-client-protocol-unstable.hpp</b>.</p> <h3>const bitfield&lt; 10, 23 &gt; zwp_text_input_v1_content_hint::sensitive_data {0x80} [static]</h3>
<p>typed text should not be stored</p>
<p>Definition at line <b>6017</b> of file <b>wayland-client-protocol-unstable.hpp</b>.</p> <h3>const bitfield&lt; 10, 23 &gt; zwp_text_input_v1_content_hint::titlecase {0x20} [static]</h3>
<p>prefer casing for titles and headings (can be language dependent)</p>
<p>Definition at line <b>6013</b> of file <b>wayland-client-protocol-unstable.hpp</b>.</p> <h3>const bitfield&lt; 10, 23 &gt; zwp_text_input_v1_content_hint::uppercase {0x10} [static]</h3>
<p>prefer uppercase letters</p>
<p>Definition at line <b>6011</b> of file <b>wayland-client-protocol-unstable.hpp</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for Wayland++ from the source code.</p>
