---
title: "CiderWebmail::Part(3)"
name: "ciderwebmail-part"
section: "3"
letter: "c"
url: "/docs/linux/man/3-ciderwebmail-part/"
description: "CiderWebmail::Part"
---

<h3><b>main_body_part()</b></h3>
<p>Returns the main body part for using when forwarding/replying the message.</p> <h3><b>body()</b></h3>
<p>returns the body of the part unless body({ raw =&gt; 1}) is specified converting the body to utf-8 will be attempted</p> <h3><b>_decode_body()</b></h3>
<p>attempt a best-effort $charset to utf-8 conversion</p> <h3><b>part_id()</b></h3>
<p>returns the part_id of the part</p> <h3><b>body_id()</b></h3>
<p>returns the body_id of the part or undef</p> <h3><b>guess_recipient()</b></h3>
<p>Tries to guess the recipient address used to deliver this message to this mailbox. Used for suggesting a From address on reply/forward.</p> <h3><b>handler()</b></h3>
<p>returns a CiderWebmail::Part::FooBar object for the specified part</p> <h3><b>icon()</b> {</h3>
<p>returns the name of a icon representing the content type fo the part</p> <h3><b>render()</b></h3>
<p>render a CiderWebmail::Part. just a stub - override in CiderWebmail::Part::FooBar</p> <h3><b>cid()</b></h3>
<p>returns the Content-ID of the part</p> <h3><b>content_type()</b></h3>
<p>returns the content type of the CiderWebmail::Part</p> <h3><b>name()</b></h3>
<p>returns the name of the part or &quot;(attachment|part) content/type&quot;</p> <h3><b>file_name()</b></h3>
<p>returns a best-guess file_name if one was supplied or undef</p> <h3><b>is_attachment()</b></h3>
<p>returns true if the body disposition indicates it is an attachment</p> <h3><b>bodydisp()</b></h3>
<p>returnes the body disposition hash (if it exists) or undef</p> <h3><b>attachment()</b></h3>
<p>returns true if the bodydisp indicates it is a attachment</p> <h3><b>bodyparms()</b></h3>
<p>returnes the bodyparms hash (if it exists) or undef</p> <h3>uri_download</h3>
<p>returns an http url to access the part</p> <h3>uri_render</h3>
<p>returns an http url to render the part</p> <h3>is_root_part</h3>
<p>returns true if this part is the root part (RFC822 message)</p>
