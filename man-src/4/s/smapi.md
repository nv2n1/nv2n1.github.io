---
title: "smapi(4)"
name: "smapi"
section: "4"
letter: "s"
url: "/docs/linux/man/4-smapi/"
description: "smapi – System Management Application Program Interface driver"
---

<p><code>smapi</code> – System Management Application Program Interface driver</p> <h2>DESCRIPTION</h2>
<p>Many IBM Thinkpad laptops utilize a special software interface known as SMAPI (System Management Application Program Interface). This interface controls various aspects of the system including:</p>
<ul> <li>System Interface (the BIOS can store system information such as the system identifier),</li> <li>System Configuration (where devices such as the display can be configured),</li> <li>Power Management (software can interact with the SMAPI BIOS for Power Management control).</li>
</ul>
<p>Client software must locate a “header image” stored in the <code>F000</code> segment in the Thinkpad ROM (read-only memory), which resides at the 16-byte boundary. This is considered the “Entry Point” for the service.</p>
<p>The “header image” stores information like:</p>
<ul> <li>signature,</li> <li>SMAPI version (major and minor),</li> <li>header image length,</li> <li>checksum information (which verifies the image),</li> <li>an Information Word (used to identify the BIOS service level),</li> <li>Real Mode Entry Point (where clients using the Real/V86 mode for the far-call value),</li> <li>and finally a 16-bit/32-bit Protected Mode Entry Point: base code address which specifies the BIOS physical address. The client must prepare a 64 kilobyte selector for this BIOS).</li>
</ul>
<p>To invoke the SMAPI BIOS, a far-call must be used on the entry point specified in the header file. All other information should be stored in the client data area. The client is required to prepare both an input and output parameter in a data area of its own. This area can be “informed” by pushing those pointers into its stack before the far-calls.</p>
<p>The SMAPI BIOS uses the stack and data areas with the selector during a BIOS invocation, thus the caller must define the same privilege area as the BIOS.</p>
<p>The parameter structure will be made up by using the input and output fields prepared by the caller. The input field will specify the function request to the BIOS. The BIOS will then drop a return value into the output field. These fields are made up of three parts. The first holds parameters, function numbers, and return codes. The next will contain an offset in hexadecimal. Finally a length field which is comprised of Byte, Word, or Double Word.</p> <h2>SEE ALSO</h2>
<p><cite><i>IBM Thinkpad 560/560E Technical Reference</i>, 06J0536 S76H-7587-01.</cite></p>
<p><cite><i>IBM Thinkpad 560Z Technical Reference</i>, xxxxxxx xxxx-xxxx-xx.</cite></p>
<p><cite><i>IBM Thinkpad 600 Technical Reference</i>, xxxxxxx xxxx-xxxx-xx.</cite></p>
<p><cite><i>IBM Thinkpad 760XD/760XL/765D/765L Technical Reference</i>, 06J0537 S30H-2433-02.</cite></p>
<p><cite><i>IBM Thinkpad 770 Technical Reference</i>, 05L1739 S05L-1739-00.</cite></p> <h2>AUTHORS</h2>
<p>The <code>smapi</code> driver was written by Matthew N. Dodd &lt;<a href="mailto:mdodd@FreeBSD.org">mdodd@FreeBSD.org</a>&gt;. This manual page was written by Tom Rhodes &lt;<a href="mailto:trhodes@FreeBSD.org">trhodes@FreeBSD.org</a>&gt; and Matthew N. Dodd &lt;<a href="mailto:mdodd@FreeBSD.org">mdodd@FreeBSD.org</a>&gt;.</p>
