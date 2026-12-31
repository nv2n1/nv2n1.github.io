---
title: "wl_message(3)"
name: "wl_message"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wl_message/"
description: "wl_message"
---

<p>wl_message</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wayland-util.h&gt;</code></pre><h3>Data Fields</h3><p>const char * name const char * signature const struct wl_interface ** types</p><h2>Detailed Description</h2>
<p>Protocol message signature</p>

<p>A <b>wl_message</b> describes the signature of an actual protocol message, such as a request or event, that adheres to the Wayland protocol wire format. The protocol implementation uses a <b>wl_message</b> within its demarshal machinery for decoding messages between a compositor and its clients. In a sense, a <b>wl_message</b> is to a protocol message like a class is to an object.</p>

<p>The <b>name</b><b> of a </b><b>wl_message</b><b> is the name of the corresponding protocol message.</b></p>

<p>The <b>signature</b><b> is an ordered list of symbols representing the data types of message arguments and, optionally, a protocol version and indicators for nullability. A leading integer in the </b><b>signature</b><b> indicates the </b><i>since</i><b> version of the protocol message. A </b>?<b> preceding a data type symbol indicates that the following argument type is nullable. While it is a protocol violation to send messages with non-nullable arguments set to </b>NULL<b>, event handlers in clients might still get called with non-nullable object arguments set to </b>NULL<b>. This can happen when the client destroyed the object being used as argument on its side and an event referencing that object was sent before the server knew about its destruction. As this race cannot be prevented, clients should - as a general rule - program their event handlers such that they can handle object arguments declared non-nullable being </b>NULL<b> gracefully.</b></p>

<p>When no arguments accompany a message, <b>signature</b><b> is an empty string.</b></p>

<p>Symbols:</p>

<ul> <li>i: int</li> <li>u: uint</li> <li>f: fixed</li> <li>s: string</li> <li>o: object</li> <li>n: new_id</li> <li>a: array</li> <li>h: fd</li> <li>?: following argument (o or s) is nullable</li>
</ul>
<p>While demarshaling primitive arguments is straightforward, when demarshaling messages containing object or new_id arguments, the protocol implementation often must determine the type of the object. The <b>types</b><b> of a </b><b>wl_message</b><b> is an array of </b><b>wl_interface</b><b> references that correspond to </b>o<b> and </b>n<b> arguments in </b><b>signature</b><b>, with </b>NULL<b> placeholders for arguments with non-object types.</b></p>

<p>Consider the protocol event <b>wl_display</b> delete_id that has a single uint argument. The <b>wl_message</b> is:</p>

<pre>{ &quot;delete_id&quot;, &quot;u&quot;, [NULL] }</pre>
<p>Here, the message <b>name</b><b> is </b>&quot;delete_id&quot;<b>, the </b><b>signature</b><b> is </b>&quot;u&quot;<b>, and the argument </b><b>types</b><b> is </b>[NULL]<b>, indicating that the </b>uint<b> argument has no corresponding </b><b>wl_interface</b><b> since it is a primitive argument.</b></p>

<p>In contrast, consider a wl_foo interface supporting protocol request bar that has existed since version 2, and has two arguments: a uint and an object of type wl_baz_interface that may be NULL. Such a <b>wl_message</b><b> might be:</b></p>

<pre>{ &quot;bar&quot;, &quot;2u?o&quot;, [NULL, &amp;wl_baz_interface] }</pre>
<p>Here, the message <b>name</b><b> is </b>&quot;bar&quot;<b>, and the </b><b>signature</b><b> is </b>&quot;2u?o&quot;<b>. Notice how the </b>2<b> indicates the protocol version, the </b>u<b> indicates the first argument type is </b>uint<b>, and the </b>?o<b> indicates that the second argument is an object that may be </b>NULL<b>. Lastly, the argument </b><b>types</b><b> array indicates that no </b><b>wl_interface</b><b> corresponds to the first argument, while the type </b>wl_baz_interface<b> corresponds to the second argument.</b></p>

<p><b>See also</b></p>
<p><b>wl_argument</b></p>
<p><b>wl_interface</b></p>

<p>Wire Format</p> <h2>Field Documentation</h2> <h3>const char* wl_message::name</h3>
<p>Message name</p> <h3>const char* wl_message::signature</h3>
<p>Message signature</p> <h3>const struct <b>wl_interface</b>** wl_message::types</h3>
<p>Object argument interfaces</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for Wayland from the source code.</p>
