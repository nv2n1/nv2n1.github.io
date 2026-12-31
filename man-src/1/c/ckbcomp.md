---

title: "ckbcomp(1)"
name: "ckbcomp"
section: "1"
letter: "c"
url: "/docs/linux/man/1-ckbcomp/"
description: "ckbcomp – compile a XKB keyboard description to a keymap suitable for loadkeys or kbdcontrol"
---

<p>ckbcomp – compile a XKB keyboard description to a keymap suitable for loadkeys or kbdcontrol</p>
 <h2>SYNOPSIS</h2>
<pre><code>ckbcomp [OPTION...] [XKBLAYOUT [XKBVARIANT [XKBOPTIONS]...]]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>ckbcomp</b> keymap compiler converts a description of an XKB keyboard layout into a console keymap that can be read directly by <b><a href="/docs/linux/man/1-loadkeys/">loadkeys</a></b>(1) or <b>kbdcontrol</b>(1).</p>
<p>On its standard output <b>ckbcomp</b> dumps the generated keyboard definition. The most important difference between the arguments of <b><a href="/docs/linux/man/1-setxkbmap/">setxkbmap</a></b>(1) and the arguments of <b>ckbcomp</b> is the additional parameter <i>-charmap</i> when non-Unicode keyboard map is wanted. Without <i>-charmap</i> <b>ckbcomp</b> will generate Unicode keyboard.</p>

 <h2>OPTIONS</h2> <h3>General options</h3>
<dl> 
<dt><b>-?</b>,<b>-help</b></dt> 
<dd>Print a usage message and exit.</dd> 
<dt><b>-charmap </b><i>charmap</i></dt> 
<dd>The encoding to use for the output keymap. There should be an character mapping table defining this encoding in <i>/usr/share/consoletrans</i>. Definitions of the following charmaps are provided: <b>ARMSCII-8</b>, <b>CP1251</b>, <b>CP1255</b>, <b>CP1256</b>, <b>GEORGIAN-ACADEMY</b>, <b>GEORGIAN-PS</b>, <b>IBM1133</b>, <b>ISIRI-3342</b>, <b>ISO-8859-1</b>, <b>ISO-8859-2</b>, <b>ISO-8859-3</b>, <b>ISO-8859-4</b>, <b>ISO-8859-5</b>, <b>ISO-8859-6</b>, <b>ISO-8859-7</b>, <b>ISO-8859-8</b>, <b>ISO-8859-9</b>, <b>ISO-8859-10</b>, <b>ISO-8859-11</b>, <b>ISO-8859-13</b>, <b>ISO-8859-14</b>, <b>ISO-8859-15</b>, <b>ISO-8859-16</b>, <b>KOI8-R</b>, <b>KOI8-U</b>, <b>TIS-620</b> and <b>VISCII</b>.  </dd> 
<dt><b>-I</b><i>dir</i></dt> 
<dd>Look in the top-level directory <i>dir</i> for files included by the keymap description. This option may be used multiple times. If a file can not be found in any of the specified directories, it will be searched also in some other standard locations, such as <i>/etc/console-setup/ckb</i>, <i>/usr/share/X11/xkb</i> and <i>/etc/X11/xkb</i>  </dd> 
<dt><b>-v </b><i>level</i></dt> 
<dd>Set level of detail for listing. The argument <i>level</i> must be a number from 1 to 10.</dd> 
<dt><b>-compact</b></dt> 
<dd>Generate a compact keymap with at most two xkb groups and two levels in each or only one xkb-group and up to four levels.</dd> 
<dt><b>-freebsd</b></dt> 
<dd>Generate a keymap for FreeBSD.</dd> 
<dt><b>-backspace </b>[<b>bs</b>|<b>del</b>]</dt> 
<dd>Specifies the behaviour of the <small>&lt;BackSpace&gt;</small> and <small>&lt;Delete&gt;</small> keys. Value <b>bs</b> specifies VT100-conformant behaviour: <small>&lt;BackSpace&gt;</small> will generate <b>^H</b> <small>(ASCII BS)</small> and <small>&lt;Delete&gt;</small> will generate <b>^?</b> <small>(ASCII DEL).</small> Value <b>del</b> specifies VT220-conformant behavior: <small>&lt;BackSpace&gt;</small> will generate <b>^?</b> <small>(ASCII DEL)</small> and <small>&lt;Delete&gt;</small> will generate a special function sequence.  </dd>
</dl> <h3>XKB Keyboard Description</h3>
<p>The keyboard layout, variant and options components can be also specified directly on the command line. See the synopsis of the command.</p>
<dl> 
<dt><b>-symbols </b><i>name</i></dt> 
<dd>Specifies the symbols component name of the XKB keyboard description.</dd> 
<dt><b>-keycodes </b><i>name</i></dt> 
<dd>Specifies the keycodes component name of the XKB keyboard description.</dd> 
<dt><b>-rules </b><i>name</i></dt> 
<dd>The name of the rules file to use.</dd> 
<dt><b>-model </b><i>name</i></dt> 
<dd>Specifies the keyboard model used to choose the component names.</dd> 
<dt><b>-layout </b><i>name</i></dt> 
<dd>Specifies the layout used to choose the component names.</dd> 
<dt><b>-variant </b><i>name</i></dt> 
<dd>Specifies the layout variant used to choose the component names.</dd> 
<dt><b>-option </b><i>name</i></dt> 
<dd>Adds an option used to choose component names.  </dd>
</dl> <h2>FILES</h2>
<p><i>/usr/share/consoletrans</i> <br/> <i>/etc/console-setup/ckb</i> <br/> <i>/usr/share/X11/xkb</i> <br/> <i>/etc/X11/xkb</i></p>
 <h2>NOTES</h2>
<p>If the option <i>-freebsd</i> is used together with <i>-backspace del</i>, then the key <small>&lt;Delete&gt;</small> will generate the special code <b>fkey70</b>. It is your responsibility to assign the appropriate sequence to this special code by using the following command: <br/>
</p>
<pre>kbdcontrol -f 70 &quot;`printf '\033[3~'`&quot;
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-keyboard/">keyboard</a></b>(5), <b><a href="/docs/linux/man/1-setxkbmap/">setxkbmap</a></b>(1)</p>
