---
title: "freefare_get_tag_friendly_name(3)"
name: "freefare_get_tag_friendly_name"
section: "3"
letter: "f"
url: "/docs/linux/man/3-freefare_get_tag_friendly_name/"
description: "freefare_get_tags, freefare_get_tag_type, freefare_get_tag_friendly_name, freefare_get_tag_uid, freefare_free_tag, freefare_free_tags – Generic target manipulation functions"
---

<p><code>freefare_get_tags</code>, <code>freefare_get_tag_type</code>, <code>freefare_get_tag_friendly_name</code>, <code>freefare_get_tag_uid</code>, <code>freefare_free_tag</code>, <code>freefare_free_tags</code> – Generic target manipulation functions</p> <h2>LIBRARY</h2>
<p>Mifare card manipulation library (libfreefare, -lfreefare)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;freefare.h&gt;
MifareTag *
freefare_get_tags(nfc_device_t *device);
enum mifare_tag_type {
    ULTRALIGHT,
    CLASSIC_1K,
    CLASSIC_4K
};
enum mifare_tag_type
freefare_get_tag_type(MifareTag tag);
const char *
freefare_get_tag_friendly_name(MifareTag tag);
char *
freefare_get_tag_uid(MifareTag tag);
void
freefare_free_tag(MifareTag tags);
void
freefare_free_tags(MifareTag *tags);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>freefare_*</code>() family of functions allow agnostic access to the <var>MifareTag</var> present on a given NFC device.</p>
<p><code>freefare_get_tags</code>() returns a NULL-terminated list of <var>MifareTag</var> present on <var>device</var>. This list has to be freed after usage by either:</p>
<ul> <li>calling the <code>freefare_free_tags</code>() function. All tags in the list are automatically freed;</li> <li>calling the <code>freefare_free_tag</code>() function to free each tag in the list individually, and freeing the list itself using the <code>free</code>() function.</li>
</ul>
<p>Because of the nature of the target detection process, any previously detected target will be in an inconsistent state after a call to <code>freefare_get_tags</code>(). It is the programmer's responsibility to free these targets before calling the <code>freefare_get_tags</code>() function.</p>
<p>Information about a given <var>MifareTag</var> can be gathered using the <code>freefare_get_tag_type</code>(), <code>freefare_get_tag_uid</code>() and <code>freefare_get_tag_friendly_name</code>() functions.</p> <h2>RETURN VALUES</h2>
<p>Unless stated otherwise, all functions return a value greater than or equal to <var>0</var> on success or <var>-1</var> on failure.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-free/">free</a>(3), mifare_classic(3), mifare_ultralight(3)</p> <h2>AUTHORS</h2>
<p>Romain Tartiere ⟨romain@blogreen.org⟩ <br/> Romuald Conty ⟨romuald@libnfc.org⟩</p>
