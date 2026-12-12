---
title: "tpm_nvread(8)"
name: "tpm_nvread"
section: "8"
letter: "t"
url: "/docs/linux/man/8-tpm_nvread/"
description: "tpm_nvread"
---

<p>tpm_nvread</p>
<h2>Synopsis</h2>
<p><code>tpm_nvread [</code><code>OPTIONS</code><code>]</code></p>
<h2>Description</h2>
<p><code>tpm_nvread</code> reads data from an NVRAM area and either displays them or writes them into a file. The user must provide the index of the NVRAM area. If the user provided the number of bytes to read then this will be the maximum number of bytes that will be read from the NVRAM area, otherwise the whole NVRAM area will be read. Some NVRAM areas only allow read sizes of zero, i.e., NVRAM area with index 0. Optionally an offset into the NVRAM area can be given where the reading of the data is to start. If the NVRAM area has permission bits set that require owner or NVRAM area authentication, then the password must be provided via the password option. </p>
<p> The following options are supported:</p>
<dl>
<dt><code>-h, --help</code></dt>
<dd>Display command usage info.</dd>
<dt><code>-v, --version</code></dt>
<dd>Display command version info.</dd>
<dt><code>-l, --log [none|error|info|debug]</code></dt>
<dd>Set logging level.</dd>
<dt><code>-u, --unicode</code></dt>
<dd>Use TSS UNICODE encoding for passwords to comply with applications using TSS popup boxes</dd>
<dt><code>-z, --well-known</code></dt>
<dd>Use a secret of all zeros (20 bytes of zeros) as either the NVRAM area or owner secret.</dd>
<dt><code>-p, --password</code></dt>
<dd>Depending on what type of authentication is required for the NVRAM area, this must either be the NVRAM area or owner password. </dd>
<p> A password may be directly provided for example by using &#8216;&#8211;password=password&#8217; or &#8216;-ppassword&#8217;. If no password is provided then the program will prompt the user for the password.</p>
<dt><code>-i, --index</code></dt>
<dd>The index of the NVRAM area. The parameter may either be a decimal number or a hexadecimal number starting with &#8216;0x&#8217;.</dd>
<dt><code>-s, --size</code></dt>
<dd>The number of bytes to read from the NVRAM area. The parameter may either be a decimal number or a hexadecimal number starting with &#8216;0x&#8217;.</dd>
<dt><code>-n, --offset</code> (optional parameter)</dt>
<dd>The offset into the NVRAM area from where to start reading. The parameter may either be a decimal number or a hexadecimal number starting with &#8216;0x&#8217;.</dd>
<dt><code>-f, --filename</code> (optional parameter)</dt>
<dd>The name of a file the read data will be written into. If no filename is given the data will be printed to stdout.</dd></dl>
<h2>See Also</h2>
<p><code><a href="/docs/linux/man/8-tpm_nvdefine/">tpm_nvdefine</a></code>(8), <code><a href="/docs/linux/man/8-tpm_nvinfo/">tpm_nvinfo</a></code>(8), <code><a href="/docs/linux/man/8-tpm_nvrelease/">tpm_nvrelease</a></code>(8), <code><a href="/docs/linux/man/8-tpm_nvwrite/">tpm_nvwrite</a></code>(8)</p>
<h2>Reporting Bugs</h2>
<p>Report bugs to &lt;trousers-users [at] lists.sourceforge.net&gt;</p>
