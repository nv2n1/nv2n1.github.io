---
title: "ekb_insert(1)"
name: "ekb_insert"
section: "1"
letter: "e"
url: "/docs/linux/man/1-ekb_insert/"
description: "ekb_insert – manual page for ekb_insert 3.5.1"
---

<p>ekb_insert – manual page for ekb_insert 3.5.1</p> <h2>SYNOPSIS</h2>
<pre><code>ekb_insert [options] [names]</code></pre><h2>DESCRIPTION</h2>
<p>ekb_insert 3.5.1</p>
<p>Insert example files into an E knowledge base. Each non-option argument is considered as one individual example file. For most applications this is obsolete, use ekb_ginsert instead.</p>
<p>Options</p>
<p><b>-h</b></p>
<p><b>--help</b></p>
<dl> 
 
<dd>Print a short description of program usage and options.</dd>
</dl>
<p><b>-V</b></p>
<p><b>--version</b></p>
<dl> 
 
<dd>Print the version number of the program.</dd>
</dl>
<p><b>-v</b></p>
<p><b>--verbose[=</b>&lt;arg&gt;]</p>
<dl> 
 
<dd>Verbose comments on the progress of the program. The short form or the long form without the optional argument is equivalent to <b>--verbose</b>=<i>1</i>.</dd>
</dl>
<p><b>-n</b> &lt;arg&gt;</p>
<p><b>--name=</b>&lt;arg&gt;</p>
<dl> 
 
<dd>Give the name of the new problem. If not given, the program will take the name of the first input file, or, if &lt;stdin&gt; is read, a name of the form '__problem__i', where i is magically computed from the existing knowledge base.</dd>
</dl>
<p><b>-k</b> &lt;arg&gt;</p>
<p><b>--knowledge-base=</b>&lt;arg&gt;</p>
<dl> 
 
<dd>Select the knowledge base. If not given, select E_KNOWLEDGE.</dd>
</dl> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;schulz@eprover.org&gt;. Please include the following, if possible:</p>
<p>* The version of the package as reported by <b>eprover --version</b>.</p>
<p>* The operating system and version.</p>
<p>* The exact command line that leads to the unexpected behaviour.</p>
<p>* A description of what you expected and what actually happened.</p>
<p>* If possible all input files necessary to reproduce the bug.</p> <h2>COPYRIGHT</h2>
<p>Copyright 1998-2026 by Stephan Schulz, schulz@eprover.org, and the E contributors (see DOC/CONTRIBUTORS).</p>
<p>This program is a part of the distribution of the equational theorem prover E. You can find the latest version of the E distribution as well as additional information at http://www.eprover.org</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program (it should be contained in the top level directory of the distribution in the file COPYING); if not, write to the Free Software Foundation, Inc., 59 Temple Place, Suite 330, Boston, MA 02111-1307 USA</p>
<p>We welcome bug reports and even reasonable questions. If the prover behaves in an unexpected way, please include the following information:</p>
<p>- What did you observe? - What did you expect? - The output of `eprover <b>--version</b>` - The full commandline that lead to the unexpected behaviour - The input file(s) that lead to the unexpected behaviour</p>
<p>Most bug reports should be send to &lt;schulz@eprover.org&gt;. Bug reports with respect to the HO-version should be send to or at least copied to &lt;jasmin.blanchette@gmail.com&gt;. Please remember that this is an unpaid volunteer service.</p>
<p>The original copyright holder can be contacted via email or as</p>
<p>Stephan Schulz DHBW Stuttgart Fakultaet Technik Informatik Lerchenstrasse 1 70174 Stuttgart Germany</p>
