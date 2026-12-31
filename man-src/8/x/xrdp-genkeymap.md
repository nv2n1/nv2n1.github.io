---
title: "xrdp-genkeymap(8)"
name: "xrdp-genkeymap"
section: "8"
letter: "x"
url: "/docs/linux/man/8-xrdp-genkeymap/"
description: "xrdp-genkeymap – key map generator for XRDP"
---

<p><b>xrdp-genkeymap</b> - key map generator for XRDP</p>
 <h2>SYNTAX</h2>
<p><b>xrdp-genkeymap</b> <i>file</i></p>
 <h2>DESCRIPTION</h2>
<p><b>xrdp-genkeymap</b> extracts the key map used by the currently running X session to generated a mapping from Remote Desktop Protocol (RDP) key codes to X keysyms and Unicode code points.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><i>outfile</i></dt> 
<dd>The key map information is stored in the file named <i>outfile</i>.  </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>/etc/xrdp/km-XXXXXXXX.ini</i></dt> 
<dd>Files containing the keyboard mapping for language <i>XXXXXXXX</i>, which is a 8 digit hexadecimal number identifying the country and language code.</dd>
</dl> <dl> 
<dt><b>00000405</b></dt> 
<dd>cs Czech</dd> 
<dt><b>00000407</b></dt> 
<dd>de German</dd> 
<dt><b>00000409</b></dt> 
<dd>en-us US English</dd> 
<dt><b>0000040c</b></dt> 
<dd>fr French</dd> 
<dt><b>00000410</b></dt> 
<dd>it Italian</dd> 
<dt><b>00000416</b></dt> 
<dd>br Portuguese (Brazil)</dd> 
<dt><b>00000419</b></dt> 
<dd>ru Russian</dd> 
<dt><b>0000041d</b></dt> 
<dd>se Swedish</dd> 
<dt><b>00000809</b></dt> 
<dd>en-uk UK English</dd>
</dl>  <h2>AUTHORS</h2>
<p>Jay Sorg &lt;jsorg71@users.sourceforge.net&gt; <br/> Simone Fedele &lt;ilsimo@users.sourceforge.net&gt;</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-xrdp/">xrdp</a></b>(8), <b><a href="/docs/linux/man/1-setxkbmap/">setxkbmap</a></b>(1), <b><a href="/docs/linux/man/7-unicode/">unicode</a></b>(7)</p>
<p>Description of Keyboard Input mapping on the <a href="https://github.com/FreeRDP/FreeRDP/wiki/Keyboard">FreeRDP wiki</a></p>
<p>For more info on <b>xrdp</b> see <a href="http://www.xrdp.org/">http://www.xrdp.org/</a></p>
