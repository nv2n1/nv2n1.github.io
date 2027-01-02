---
title: "wayland_server_zwp_text_input_v3_content_hint(3)"
name: "wayland_server_zwp_text_input_v3_content_hint"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wayland_server_zwp_text_input_v3_content_hint/"
description: "wayland::server::zwp_text_input_v3_content_hint – content hint"
---

<p>wayland::server::zwp_text_input_v3_content_hint – content hint</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wayland-server-protocol-unstable.hpp&gt;</code></pre><h3>Static Public Attributes</h3><p>static const wayland::detail::bitfield&lt; 10, 28 &gt; none no special behavior static const wayland::detail::bitfield&lt; 10, 28 &gt; completion suggest word completions static const wayland::detail::bitfield&lt; 10, 28 &gt; spellcheck suggest word corrections static const wayland::detail::bitfield&lt; 10, 28 &gt; auto_capitalization switch to uppercase letters at the start of a sentence static const wayland::detail::bitfield&lt; 10, 28 &gt; lowercase prefer lowercase letters static const wayland::detail::bitfield&lt; 10, 28 &gt; uppercase prefer uppercase letters static const wayland::detail::bitfield&lt; 10, 28 &gt; titlecase prefer casing for titles and headings (can be language dependent) static const wayland::detail::bitfield&lt; 10, 28 &gt; hidden_text characters should be hidden static const wayland::detail::bitfield&lt; 10, 28 &gt; sensitive_data typed text should not be stored static const wayland::detail::bitfield&lt; 10, 28 &gt; latin just Latin characters should be entered static const wayland::detail::bitfield&lt; 10, 28 &gt; multiline the text input is multiline</p><h2>Detailed Description</h2>
<p>content hint</p>
<p>Content hint is a bitmask to allow to modify the behavior of the text input.</p>
<p>Definition at line <b>7383</b> of file <b>wayland-server-protocol-unstable.hpp</b>.</p> <h2>Member Data Documentation</h2> <h3>const wayland::detail::bitfield&lt;10, 28&gt; wayland::server::zwp_text_input_v3_content_hint::auto_capitalization [static]</h3>
<p>switch to uppercase letters at the start of a sentence</p>
<p>Definition at line <b>7396</b> of file <b>wayland-server-protocol-unstable.hpp</b>.</p> <h3>const wayland::detail::bitfield&lt;10, 28&gt; wayland::server::zwp_text_input_v3_content_hint::completion [static]</h3>
<p>suggest word completions</p>
<p>Definition at line <b>7392</b> of file <b>wayland-server-protocol-unstable.hpp</b>.</p> <h3>const wayland::detail::bitfield&lt;10, 28&gt; wayland::server::zwp_text_input_v3_content_hint::hidden_text [static]</h3>
<p>characters should be hidden</p>
<p>Definition at line <b>7404</b> of file <b>wayland-server-protocol-unstable.hpp</b>.</p> <h3>const wayland::detail::bitfield&lt;10, 28&gt; wayland::server::zwp_text_input_v3_content_hint::latin [static]</h3>
<p>just Latin characters should be entered</p>
<p>Definition at line <b>7408</b> of file <b>wayland-server-protocol-unstable.hpp</b>.</p> <h3>const wayland::detail::bitfield&lt;10, 28&gt; wayland::server::zwp_text_input_v3_content_hint::lowercase [static]</h3>
<p>prefer lowercase letters</p>
<p>Definition at line <b>7398</b> of file <b>wayland-server-protocol-unstable.hpp</b>.</p> <h3>const wayland::detail::bitfield&lt;10, 28&gt; wayland::server::zwp_text_input_v3_content_hint::multiline [static]</h3>
<p>the text input is multiline</p>
<p>Definition at line <b>7410</b> of file <b>wayland-server-protocol-unstable.hpp</b>.</p> <h3>const wayland::detail::bitfield&lt;10, 28&gt; wayland::server::zwp_text_input_v3_content_hint::none [static]</h3>
<p>no special behavior</p>
<p>Definition at line <b>7390</b> of file <b>wayland-server-protocol-unstable.hpp</b>.</p> <h3>const wayland::detail::bitfield&lt;10, 28&gt; wayland::server::zwp_text_input_v3_content_hint::sensitive_data [static]</h3>
<p>typed text should not be stored</p>
<p>Definition at line <b>7406</b> of file <b>wayland-server-protocol-unstable.hpp</b>.</p> <h3>const wayland::detail::bitfield&lt;10, 28&gt; wayland::server::zwp_text_input_v3_content_hint::spellcheck [static]</h3>
<p>suggest word corrections</p>
<p>Definition at line <b>7394</b> of file <b>wayland-server-protocol-unstable.hpp</b>.</p> <h3>const wayland::detail::bitfield&lt;10, 28&gt; wayland::server::zwp_text_input_v3_content_hint::titlecase [static]</h3>
<p>prefer casing for titles and headings (can be language dependent)</p>
<p>Definition at line <b>7402</b> of file <b>wayland-server-protocol-unstable.hpp</b>.</p> <h3>const wayland::detail::bitfield&lt;10, 28&gt; wayland::server::zwp_text_input_v3_content_hint::uppercase [static]</h3>
<p>prefer uppercase letters</p>
<p>Definition at line <b>7400</b> of file <b>wayland-server-protocol-unstable.hpp</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for Wayland++ from the source code.</p>
