---
title: "reglookup(1)"
name: "reglookup"
section: "1"
letter: "r"
url: "/docs/linux/man/1-reglookup/"
description: "reglookup – Windows NT+ registry reader/lookup tool"
---

<p>reglookup – Windows NT+ registry reader/lookup tool</p> <h2>SYNOPSIS</h2>
<pre><code>reglookup [options] registry-file</code></pre><h2>DESCRIPTION</h2>
<p>reglookup is designed to read windows registry elements and print them out to stdout in a CSV-like format. It has filtering options to narrow the focus of the output. This tool is designed to work with on Windows NT-based registries.</p> <h2>OPTIONS</h2>
<p><b>reglookup</b> accepts the following parameters:</p>
<dl> 
<dt><b>-p </b><i>prefix-filter</i></dt> 
<dd>Specify a path prefix filter. Only keys/values under this registry path will be output.</dd> 
<dt><b>-t </b><i>type-filter</i></dt> 
<dd>Specify a type filter. Only elements which match this registry data type will be printed. Acceptable values are: <b>NONE, SZ, EXPAND_SZ, BINARY, DWORD, DWORD_BE,</b> <b>LINK, MULTI_SZ, RSRC_LIST, RSRC_DESC, RSRC_REQ_LIST, QWORD</b> <b></b>and <b>KEY</b> <b></b>.</dd> 
<dt><b>-h</b></dt> 
<dd>Enables the printing of a column header row. (default)</dd> 
<dt><b>-i</b></dt> 
<dd>Printed values inherit the timestamp of their parent key, which is printed along with them. Note that this timestamp is not necessarily meaningful for any given value values because timestamps are saved on keys only and you cannot tell which value has been modified since a change to any value of a given key would update the time stamp.</dd> 
<dt><b>-H</b></dt> 
<dd>Disables the printing of a column header row.</dd> 
<dt><b>-s</b></dt> 
<dd>Adds five additional columns to output containing information from key security descriptors and rarely used fields. The columns are: owner, group, sacl, dacl, class. (This feature's output has not been extensively tested.)</dd> 
<dt><b>-S</b></dt> 
<dd>Disables the printing of security descriptor information. (default)</dd> 
<dt><b>-v</b></dt> 
<dd>Verbose output.</dd> 
<dt><i>registry-file</i></dt> 
<dd>Required argument. Specifies the location of the registry file to read. The system registry files should be found under: <b>%SystemRoot%/system32/config</b>.</dd>
</dl> <h2>OUTPUT</h2>
<p><b>reglookup</b> generates comma-separated values (CSV) and writes them to stdout. The format is designed to simplify parsing algorithms of other tools by quoting CSV special characters using a common hexadecimal format. Specifically, special characters or non-ascii bytes are converted to &quot;%XX&quot; where XX is the hexadecimal value for the byte.</p>
<p>The number of columns or fields in each line is fixed for a given run of the program, but may vary based on the command line options provided. See the header line for information on which fields are available and what they contain.</p>
<p>Some fields in some lines may contain sub-fields which require additional delimiters. If these sub-delimiters occur in these sub-fields, they are also encoded in the same way as commas or other special characters are. Currently, the second, third, and fourth level delimiters are &quot;|&quot;, &quot;:&quot;, and &quot; &quot;, respectively. These are particularly important to take note of when security attributes are printed. Please note that these delimiters may occur in fields that are not sub-delimited, and should not be interpreted as special.</p>
<p>Security attributes of registry keys have a complex structure which is outlined here. Each key will generally have an associated ACL (Access Control List), which is made up of ACEs (Access Control Entries). Each ACE is delimited by the secondary delimiter mentioned above, &quot;|&quot;. The fields within an ACE are delimited by the third-level delimiter, &quot;:&quot;, and consist of a SID, the ACE type (ALLOW, DENY, etc), a list of access rights, and a list of flags. The last two fields are delimited by the fourth-level delimiter &quot; &quot;. These final lists are simply human-readable interpretations of bits. The access rights abbreviations are listed below along with their Microsoft-assigned names:</p>

<pre>      QRY_VAL		KEY_QUERY_VALUE
      SET_VAL		KEY_SET_VALUE
      CREATE_KEY	KEY_CREATE_SUB_KEY
      ENUM_KEYS		KEY_ENUMERATE_SUB_KEYS
      NOTIFY		KEY_NOTIFY
      CREATE_LNK	KEY_CREATE_LINK
      WOW64_64		KEY_WOW64_64KEY
      WOW64_32		KEY_WOW64_32KEY
      DELETE		DELETE
      R_CONT		READ_CONTROL
      W_DAC		WRITE_DAC
      W_OWNER		WRITE_OWNER
      SYNC		SYNCHRONIZE
      SYS_SEC		ACCESS_SYSTEM_SECURITY
      MAX_ALLWD		MAXIMUM_ALLOWED
      GEN_A		GENERIC_ALL
      GEN_X		GENERIC_EXECUTE
      GEN_W		GENERIC_WRITE
      GEN_R		GENERIC_READ
      </pre>
<p>And the meaning of each flag is:</p>

<pre>      OI	Object Inherit
      CI	Container Inherit
      NP	Non-Propagate
      IO	Inherit Only
      IA	Inherited ACE
      </pre>
<p>Please see the following references for more information:</p>

<pre>        http://msdn2.microsoft.com/en-gb/library/ms724878.aspx
        http://msdn2.microsoft.com/en-gb/library/aa374892.aspx
        http://msdn2.microsoft.com/en-us/library/aa772242.aspx
        http://support.microsoft.com/kb/220167
      </pre>
<p>Note that some of the bits listed above have either not been allocated by Microsoft, or simply aren't documented. If any bits are set in the above two fields that aren't recognized, a hexadecimal representation of all of these mystery bits will be included in the output. For instance, if the lowest bit and third lowest bit were not recognized while being set, the number &quot;0x5&quot; would be included as an element in the list.</p>
<p>While the ACL/ACE output format is mostly stable at this point, minor changes may be introduced in future versions.</p> <h2>EXAMPLES</h2>
<p>To read and print the contents of an entire system registry file:</p>

<pre>	reglookup /mnt/win/c/WINNT/system32/config/system
      </pre>
<p>To limit the output to just those entries under the Services key:</p>

<pre>	reglookup -p /ControlSet002/Services /mnt/win/c/WINNT/system32/config/system
      </pre>
<p>To limit the output to all registry values of type BINARY:</p>

<pre>	reglookup -t BINARY /mnt/win/c/WINNT/system32/config/system
      </pre>
<p>And to limit the output to BINARY values under the Services key:</p>

<pre>	reglookup -t BINARY -p /ControlSet002/Services /mnt/win/c/WINNT/system32/config/system
      </pre> <h2>BUGS</h2>
<p>This program has been smoke-tested against most current Windows target platforms, but a comprehensive test suite has not yet been developed. (Please report results to the development mailing list if you encounter any bugs. Sample registry files and/or patches are greatly appreciated.)</p>
<p>The SID conversions haven't been carefully checked for accuracy.</p>
<p>The MTIME conversions appear correctly produce the stored UTC timestamp. However, due to the periodicity of registry writes, and the complexity of the conversion, a small amount of error (on the order of seconds) may be possible. The documentation available online from Microsoft on this field is very poor.</p>
<p>For more information on registry format details, see: http://sentinelchicken.com/research/registry_format/</p> <h2>CREDITS</h2>
<p>This program was initially based on editreg.c by Richard Sharpe. It has since been rewritten to use a modified version the regfio library written by Gerald Carter. Heavy modifications to the library and the original command line interface have been done by Timothy D. Morgan.</p>
<p>Please see source code for a full list of copyrights.</p> <h2>LICENSE</h2>
<p>Please see the file &quot;LICENSE&quot; included with this software distribution.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License version 3 for more details.</p> <h2>SEE ALSO</h2>
<p>reglookup-timeline(1) reglookup-recover(1)</p>
