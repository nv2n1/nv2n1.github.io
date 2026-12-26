---
title: "sg_read_buffer(8)"
name: "sg_read_buffer"
section: "8"
letter: "s"
url: "/docs/linux/man/8-sg_read_buffer/"
description: "sg_read_buffer – send SCSI READ BUFFER command"
---

<p>sg_read_buffer – send SCSI READ BUFFER command</p> <h2>SYNOPSIS</h2>
<pre><code>sg_read_buffer [--eh_code=EHC] [--help]
    [--hex] [--id=ID] [--inhex=FN] [--length=LEN]
    [--mode=MO] [--no_output] [--offset=OFF] [--raw]
    [--readonly] [--specific=MS] [--verbose]
    [--version] DEVICE</code></pre><h2>DESCRIPTION</h2>
<p>Sends a SCSI READ BUFFER command to the <i>DEVICE</i>, and if there is a response either decodes it, prints it in hexadecimal or sends it in binary to stdout. If a response is received for a &quot;descriptor&quot; mode then, in the absence of <i>--hex</i> and <i>--raw</i>, it is decoded. Response for non-descriptor modes are output in hexadecimal unless the <i>--raw</i> option is given.</p>
<p>The responses to the Read microcode status ('rd_microc_st' [0xf]) and Error history ('err_hist' [0x1c]) modes are decoded as described in spc6r06.pdf and earlier T10 documents.</p>
<p>This utility may be called without a <i>DEVICE</i> but with a <i>--inhex=FN</i> option instead. <i>FN</i> is expected to be a file name (or <br/> '-' for stdin). The contents of the file (or stdin stream) is assumed to be hexadecimal (or binary) data that represents a SCSI READ BUFFER command response and is decoded as such.</p> <h2>OPTIONS</h2>
<p>Arguments to long options are mandatory for short options as well.</p>
<dl> 
<dt><b>-e</b>, <b>--eh_code</b>=<i>EHC</i></dt> 
<dd><i>EHC</i> is the error history code placed in the Buffer ID field of the cdb. The Mode field is set to err_hist [0x1c]. The option is equivalent to using the '<i>--mode=eh</i> <i>--id=EHC</i>' options. If this option and one of the other options is given, then an error will be generated if they contradict. The default (maximum) response length is increased to 64 bytes when may need to be increased (if so that is noted if the output is truncated). <br/> An example is setting <i>EHC</i> to 0 in which case the error history directory will be decoded (unless <i>--hex</i> or <i>--raw</i> options is given).</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>output the usage message then exit. If used multiple times also prints the mode names and their acronyms.</dd> 
<dt><b>-H</b>, <b>--hex</b></dt> 
<dd>output the response in hexadecimal. When given twice the response is output in hex with the corresponding representation in ASCII to the right of each line. When given three time the hex is printed without addresses (indexes) at the start of each line; this type of format is suitable for the <i>--inhex=FN</i> option on a subsequent invocation.</dd> 
<dt><b>-i</b>, <b>--id</b>=<i>ID</i></dt> 
<dd>this option sets the Buffer ID field in the cdb. <i>ID</i> is a value between 0 (default) and 255 inclusive. The meaning of the Buffer ID field varies with the value in the Mode field of the cdb.</dd> 
<dt><b>-I</b>, <b>--inhex</b>=<i>FN</i></dt> 
<dd><i>FN</i> is expected to be a file name (or '-' for stdin) which contains ASCII hexadecimal or binary representing a READ BUFFER response. If known this utility will then decode that response. It is preferable to also supply the <i>--mode=MO</i>, <i>--id=ID</i> and possible <i>--specific=MS</i> options, since these are not present in the response. See the &quot;HEX, BINARY AND JSON FORMATS&quot; section in the sg3_utils manpage for more information. If the <i>--raw</i> option is also given then the contents of <i>FN</i> is treated as binary.</dd> 
<dt><b>-l</b>, <b>--length</b>=<i>LEN</i></dt> 
<dd>where <i>LEN</i> is the length, in bytes, that is placed in the &quot;allocation length&quot; field in the cdb. The default value is 4 (bytes) which is increased to 64 if the 'err_hist' mode [0x1c] is given or implied. The device may respond with less bytes. <br/> If the <i>--inhex=FN</i> option is given, then the default value of the length is increased to 8192 bytes. This length may then be reduced to match the number of bytes decoded from the contents of <i>FN</i>.</dd> 
<dt><b>-m</b>, <b>--mode</b>=<i>MO</i></dt> 
<dd>this option sets the mode field in the cdb. <i>MO</i> is a value between 0 (default) and 31 inclusive. Alternatively an abbreviation can be given. See the MODES section below. To list the available mode abbreviations use an invalid one (e.g. '--mode=xxx'). As an example, to fetch the read buffer descriptor give '--mode=desc' .</dd> 
<dt><b>-N</b>, <b>--no_output</b></dt> 
<dd>when this option is given after sending the SCSI command to the <i>DEVICE</i> the response is processed, looking for any errors, and then this utility exits. Any data read by the READ BUFFER command is ignored. <br/> May be useful for timing larger reads from the <i>DEVICE</i> buffer in 'data' mode [0x2].</dd> 
<dt><b>-o</b>, <b>--offset</b>=<i>OFF</i></dt> 
<dd>this option sets the buffer offset field in the cdb. <i>OFF</i> is a value between 0 (default) and 2**24-1 . It is a byte offset.</dd> 
<dt><b>-r</b>, <b>--raw</b></dt> 
<dd>if a response is received then it is sent in binary to stdout. When this option is given together with <i>--inhex=FN</i> then the contents of <i>FN</i> is assumed to be binary and the output of this utility is normal ASCII (i.e. _not_ in binary).</dd> 
<dt><b>-R</b>, <b>--readonly</b></dt> 
<dd>open the <i>DEVICE</i> read-only (e.g. in Unix with the O_RDONLY flag). The default is to open it read-write.</dd> 
<dt><b>-S</b>, <b>--specific</b>=<i>MS</i></dt> 
<dd>this option sets the mode specific field in the cdb. <i>MS</i> is a value between 0 and 7 as this is a 3 bit field.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>increase the level of verbosity, (i.e. debug output).</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>print the version string and then exit.</dd>
</dl> <h2>MODES</h2>
<p>Following is a list of READ BUFFER command settings for the MODE field. First is an acronym accepted by the <i>MO</i> argument of this utility. Following the acronym in square brackets are the corresponding decimal and hex values that may also be given for <i>MO</i>. The following are listed in numerical order.</p>
<dl> 
<dt>hd [0, 0x0]</dt> 
<dd>Combined header and data (obsolete in SPC-4).</dd> 
<dt>vendor [1, 0x1]</dt> 
<dd>Vendor specific.</dd> 
<dt>data [2, 0x2]</dt> 
<dd>Data.</dd> 
<dt>desc [3, 0x3]</dt> 
<dd>Descriptor: yields 4 bytes that contain an offset boundary field (1 byte) and buffer capacity (3 bytes).</dd> 
<dt>echo [10, 0xa]</dt> 
<dd>Read data from echo buffer (was called &quot;Echo buffer&quot; in SPC-3).</dd> 
<dt>echo_desc [11, 0xb]</dt> 
<dd>Echo buffer descriptor: yields 4 bytes of which the last (lowest) 13 bits represent the echo buffer capacity. The maximum echo buffer size is 4096 bytes.</dd> 
<dt>rd_microc_st [15, 0xf]</dt> 
<dd>Read microcode status. Added in spc5r20 .</dd> 
<dt>en_ex [26, 0x1a]</dt> 
<dd>Enable expander communications protocol and Echo buffer. Made obsolete in SPC-4.</dd> 
<dt>err_hist|eh [28, 0x1c]</dt> 
<dd>Error history. Either 'err_hist' or the short 'eh' abbreviation can be used for this mode. Introduced in SPC-4.</dd>
</dl> <h2>NOTES</h2>
<p>All numbers given with options are assumed to be decimal. Alternatively numerical values can be given in hexadecimal preceded by either &quot;0x&quot; or &quot;0X&quot; (or has a trailing &quot;h&quot; or &quot;H&quot;).</p> <h2>EXIT STATUS</h2>
<p>The exit status of sg_read_buffer is 0 when it is successful. Otherwise see the <a href="/docs/linux/man/8-sg3_utils/">sg3_utils</a>(8) man page.</p> <h2>AUTHORS</h2>
<p>Written by Luben Tuikov and Douglas Gilbert.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;dgilbert at interlog dot com&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2006-2023 Luben Tuikov and Douglas Gilbert <br/> This software is distributed under a BSD-2-Clause license. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p><b>sg_write_buffer(sg3_utils)</b></p>
