---
title: "pibrump(1)"
name: "pibrump"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pibrump/"
description: "pibrump – Classification Rule Dump Utility"
---

<p>pibrump – Classification Rule Dump Utility</p>
 <h2>SYNOPSIS</h2>
<pre><code>pibrump [options] file [file] [...]</code></pre><h2>DESCRIPTION</h2>
<p>Read classifier rules stored in a PIB file and print them on stdout in a format similar to the command line for program <b>int6krule</b>. The output can be read by program <b>pibruin</b> for insertion into another PIB file. The program name is short for &quot;<b>ru</b>le du<b>mp</b>&quot;.</p>

<p>This program is part of the Qualcomm Atheros Powerline Toolkit. See the <b>AMP</b> man page for an overview and installation instructions.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>-<b>q</b></dt> 
<dd>Suppresses comments used to group classification rules.  </dd> 
<dt>-<b>v</b></dt> 
<dd>Print additional information on stdout. Presently, this option has no effect.  </dd> 
<dt>-<b>?</b>,--<b>help</b></dt> 
<dd>Print program help summary on stdout. This option takes precedence over other options on the command line.  </dd> 
<dt>-<b>!</b>,--<b>version</b></dt> 
<dd>Print program version information on stdout. This option takes precedence over other options on the command line. Use this option when sending screen dumps to Atheros Technical Support so that they know exactly which version of the Linux Toolkit you are using.  </dd>
</dl> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>file</i></dt> 
<dd>The name of a valid Atheros runtime parameter file. The file is not modified by this program. The file must exist and be a valid runtime parameter file or errors will occur. By convention, runtime parameter files have a <b>.pib</b> extention but this program does not enforce that convention.  </dd>
</dl> <h2>DISCLAIMER</h2>
<p>PIB file structure and content is proprietary to Qualcomm Atheros, Ocala FL USA. Consequently, public information is not available. Qualcomm Atheros reserves the right to change the file structure or content in future firmware releases without any obligation to notify or compensate users of this program.</p>
 <h2>EXAMPLES</h2>
<p>The following example prints the classifier rules stored in file <b>abc.pib</b> on stdout. Individual rules are printed in a format that is essentially the same as that used to enter rules using program <b>int6krule</b>. Rules are grouped by their category using comments.</p>

<p> <br/> &gt; pibrump abc.pib <br/> # auto connection rules: <br/> StripRX Any VLANID Is 5 VLANID Is 10 VLANID Is 15 add perm <br/> StripRX Any VLANID Is 20 add perm <br/> CAP1 Any VLANID Is 5 VLANID Is 10 VLANID Is 15 add perm <br/> # priority mapping rules: <br/> CAP1 Any VLANID Is 20 add perm <br/> DropRX Any VLANID Is 25 add perm</p>

<p>The next example prints the classifier rules stored in file <b>def.pib</b> but output is a huge disappointment because there are no rules, much like a Rambo movie.</p>

<p> <br/> &gt; pibrump def.pib <br/> # auto connection rules: <br/> # priority mapping rules:</p>

<p>The next example shows a case where the the user has selected two rules from the first example and used them as input to program <b>int6krule</b>. There is no PIB file involved here because an MME is sent directly to the device with each command and the device will reset each time. There are times when you may not want to set rules this way.</p>

<p> <br/> &gt; int6krule StripRX Any VLANID Is 5 VLANID Is 10 VLANID Is 15 add perm <br/> # int6krule CAP1 Any VLANID Is 20 add perm</p>

<p>The next example reads classification rules from file <b>abc.pib</b> and write them to file <b>rules.txt</b> instead of the console. The rules are then read from file <b>rules.txt</b> and written into file <b>def.pib</b> using program <b>pibruin</b>. This procedure can be used to distribute a given rule set to other toolkit users.</p>

<p> <br/> &gt; pibrump abc.def &gt; rules.txt <br/> # pibruin &lt; rules.txt def.pib</p>

<p>The next example reads classification rules directly from file <b>abc.pib</b> and writes them directly into file <b>def.pib</b> using program <b>pibruin</b>.</p>

<p> <br/> &gt; pibrump abc.pib | pibruin def.pib</p>
 <h2>SEE ALSO</h2>
<p><b>int6krule</b>(7), <b>pibruin</b>(7<b>)</b></p>
 <h2>CREDITS</h2><p> Nathaniel Houghton</p>
