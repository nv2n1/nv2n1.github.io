---
title: "getpib(1)"
name: "getpib"
section: "1"
letter: "g"
url: "/docs/linux/man/1-getpib/"
description: "getpib – Qualcomm Atheros PIB Data Extractor"
---

<p>getpib – Qualcomm Atheros PIB Data Extractor</p>
 <h2>SYNOPSIS</h2>
<pre><code>getpib file offset format [length]</code></pre><h2>DESCRIPTION</h2>
<p>This program is a companion to program <b>setpib</b> and is designed to support shell scripts. It extracts PIB file parameters so that a scripting language can evaluate, manipulate or store them with minimal effort. Good scripting skills and some imagination may be required to make effective use of this program.</p>

<p>Users having a detailed knowledge of PIB content and structure can make extremely effective use of this program; however, Atheros is under no obligation to provide customers with the offset, length or format of PIB file parameters.</p>

<p>This program is part of the Qualcomm Atheros Powerline Toolkit. See the <b>AMP</b> man page for an overview and installation instructions.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>- <b>c </b><i>character</i></dt> 
<dd>The appended character. Append this character each line of output instead of newline. Use this to create a comma separated list of value, for example, by specifying a comma.  </dd> 
<dt>-<b>n</b></dt> 
<dd>Append a newline to the output.  </dd> 
<dt>-<b>q</b></dt> 
<dd>Enable quiet mode which has no effect.  </dd> 
<dt>-<b>v</b></dt> 
<dd>Verbose mode. Does nothing.  </dd> 
<dt>-<b>?</b>,--<b>help</b></dt> 
<dd>Print program help summary on stdout. This option takes precedence over other options on the command line.  </dd> 
<dt>-<b>!</b>,--<b>version</b></dt> 
<dd>Print program version information on stdout. This option takes precedence over other options on the command line. Usethis option when sending screen dumps to Atheros Technical Support so that they know exactly which version of the Linux Toolkit you are using.  </dd>
</dl> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>file</i></dt> 
<dd>The PIB filename. This argument is required and must appear first on the command line. No assumptions are made based on filename and no filename conventions are enforced; however, an invalid PIB file will be rejected.  </dd> 
<dt><i>offset</i></dt> 
<dd>The data offset in bytes expressed in hexadecimal. This argument is required and must follow the filename. A leading &quot;<b>0x</b>&quot; prefix is optional. The data <i>offset</i> plus the data <i>length</i> cannot exceed the file extent.  </dd> 
<dt><i>format</i></dt> 
<dd>The output format. This argument is required and must follow the offset. Some formats imply fixed data length. Others formats are for variable length data. The fixed data formats are <b>byte</b>, <b>word</b>, <b>long</b>, <b>hfid</b>, <b>mac</b> and <b>key</b>. The variable data formats are <b>data</b> and <b>text</b>. The formats are described in the next section.  </dd> 
<dt><i>length</i></dt> 
<dd>The data length in bytes expressed in decimal. This argument is only required for the the data formats <b>data</b> and <b>text</b>. The data <i>offset</i> plus the data <i>length</i> cannot exceed the file extent. The data <i>length</i> cannot exceed <b>1024</b>.  </dd>
</dl> <h2>FORMATS</h2>
<dl> 
<dt><b>byte</b></dt> 
<dd>Extract 1 byte and display it as an unsigned decimal integer value. The offset advances byte before starting another extraction.  </dd> 
<dt><b>word</b></dt> 
<dd>Extract 2 consecutive bytes and display them as an unsigned decimal integer value after endian conversion. The offset advances <i></i> bytes before starting another extraction.  </dd> 
<dt><b>long</b></dt> 
<dd>Extract 4 consecutive bytes and display them as an unsigned decimal integer value after endian conversion. The offset advances <b>4</b> bytes before starting another extraction.  </dd> 
<dt><b>huge</b></dt> 
<dd>Extract 8 consecutive bytes and display them as an unsigned decimal integer value after endian conversion. The offset advances <b>8</b> bytes before starting another extraction.  </dd> 
<dt><b>xbyte</b></dt> 
<dd>Extract 1 byte and display it as a hexadecimal integer value. The offset advances byte before starting another extraction.  </dd> 
<dt><b>xword</b></dt> 
<dd>Extract 2 consecutive bytes and display them as a hexadecimal integer value after endian conversion. The offset advances <i></i> bytes before starting another extraction.  </dd> 
<dt><b>xlong</b></dt> 
<dd>Extract 4 consecutive bytes and display them as a hexadecimal integer value after endian conversion. The offset advances <b>4</b> bytes before starting another extraction.  </dd> 
<dt><b>xhuge</b></dt> 
<dd>Extract 8 consecutive bytes and display them as a hexadecimal integer value after endian conversion. The offset advances <b>8</b> bytes before starting another extraction.  </dd> 
<dt><b>data </b><i>length</i></dt> 
<dd>Extract the specified number of bytes and display them as a hexadecimal string with no punctuation to separate octets. The offset advances <i>length</i> bytes before starting another extraction. The minimum length is <b>1</b>. The maximum length is <b>1024</b>.  </dd> 
<dt><b>mac</b></dt> 
<dd>Extract 6 bytes and display them as a colon-separated hexadecimal string. The offset advances 6 bytes before starting another extraction. This is similar to &quot;<b>data 6</b>&quot; but colons separate each octet.  </dd> 
<dt><b>key</b></dt> 
<dd>Extract 16 bytes and display them as a colon-separated hexadecimal string. The offset advances 16 bytes before starting another extraction. This is similar to &quot;<b>data 16</b>&quot; but colons separate each octet.  </dd> 
<dt><b>hfid</b></dt> 
<dd>Extract 64 consecutive bytes and display them as an ASCII string that terminates at the first non-printable character. The offset advances <b>64</b> bytes before starting another extraction. This is equivalent to &quot;<b>text 64</b>&quot;.  </dd> 
<dt><b>skip </b><i>length</i></dt> 
<dd>Advance the specified number of bytes without displaying anything. The offset advances by <i>length</i> bytes before starting another extraction. The minimum length is <b>1</b>. The maximum length is <b>1024</b>.  </dd> 
<dt><b>text </b><i>length</i></dt> 
<dd>Extract the specified number of bytes and display them as an ASCII string that terminates at the first non-printable character. The offset advances the specified number of bytes before starting another extraction.  </dd>
</dl> <h2>TR-069</h2>
<dl> 
<dt><b>accesspassword</b></dt> 
<dd>Extract 65 consecutive bytes and display them as an ASCII string that terminates at the first non-printable character. The offset advances <b>65</b> bytes before starting another extraction. This format is equivalent to &quot;<b>text 65</b>&quot;.  </dd> 
<dt><b>accessusername</b></dt> 
<dd>Extract 33 consecutive bytes and display them as an ASCII string that terminates at the first non-printable character. The offset advances <b>33</b> bytes before starting another extraction. This format is equivalent to &quot;<b>text 33</b>&quot;.  </dd> 
<dt><b>adminpassword</b></dt> 
<dd>Extract 33 consecutive bytes and display them as an ASCII string that terminates at the first non-printable character. The offset advances <b>33</b> bytes before starting another extraction. This format is equivalent to &quot;<b>text 33</b>&quot;.  </dd> 
<dt><b>adminusername</b></dt> 
<dd>Extract 33 consecutive bytes and display them as an ASCII string that terminates at the first non-printable character. The offset advances <b>33</b> bytes before starting another extraction. This format is equivalent to &quot;<b>text 33</b>&quot;.  </dd> 
<dt><b>password</b></dt> 
<dd>Extract 257 consecutive bytes and display them as an ASCII string that terminates at the first non-printable character. The offset advances <b>257</b> bytes before starting another extraction. This format is equivalent to &quot;<b>text 257</b>&quot;.  </dd> 
<dt><b>url</b></dt> 
<dd>Extract 257 consecutive bytes and display them as an ASCII string that terminates at the first non-printable character. The offset advances <b>257</b> bytes before starting another extraction. This format is equivalent to &quot;<b>text 257</b>&quot;.  </dd> 
<dt><b>username</b></dt> 
<dd>Extract 257 consecutive bytes and display them as an ASCII string that terminates at the first non-printable character. The offset advances <b>257</b> bytes before starting another extraction. This format is equivalent to &quot;<b>text 257</b>&quot;.  </dd>
</dl> <h2>EXAMPLES</h2>
<p>The following example extracts one byte from offset <b>01F7</b> of PIB file <b>abc.pib</b> and displays it as an unsigned decimal integer string. No length specification is needed because the <b>byte</b> format has an implied length of <b>1</b> byte. The displayed value is <b>232</b> because the <b>byte</b> format is decimal. We could have specified &quot;<b>data 1</b>&quot; to display the byte in hexadecimal. The return prompt appears on the display line because option <b>-n</b> was omitted.</p>

<p> <br/> # getpib abc.pib 01F7 byte <br/> 232#</p>

<p>The next example extracts two bytes at offset <b>01F7</b> and displays them as a hexadecimal string. A length of <b>2</b> is needed because the <b>data</b> format is variable length. We could have specified &quot;<b>word</b>&quot; to display these bytes as an unsigned decimal integer string. The hexadecimal string consists two octets <b>E8</b> and <b>8A</b>. The first byte is the same one extracted in the last example. The return prompt appears on a new line because option <b>-n</b> was present.</p>

<p> <br/> # getpib abc.pib 01F7 data 2 -n <br/> E88A <br/> #</p>
 <h2>DISCLAIMER</h2>
<p>PIB file structure and content is proprietary to Qualcomm Atheros, Ocala FL USA. Consequently, public information is not available. Qualcomm Atheros reserves the right to modify PIB file structure or content in future firmware releases without any obligation to notify or compensate users of this program.</p>
 <h2>SEE ALSO</h2>
<p><b>chkpib</b>(7), <b>chkpib2</b>(7), <b>modpib</b>(<b>1</b>), <b>pib2xml</b>(<b>1</b>), <b>pibcomp</b>(<b>1</b>), <b>pibdump</b>(<b>1</b>), <b>setpib</b>(<b>1</b>), <b>xml2pib</b>(<b>1</b>)</p>
 <h2>CREDITS</h2><p> Charles Maier</p>
