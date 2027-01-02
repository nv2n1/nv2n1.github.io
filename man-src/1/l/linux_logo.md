---
title: "linux_logo(1)"
name: "linux_logo"
section: "1"
letter: "l"
url: "/docs/linux/man/1-linux_logo/"
description: "linux_logo – Color ANSI penguin logo w/ system information."
---

<p>linux_logo – Color ANSI penguin logo w/ system information.</p> <h2>SYNOPSIS</h2>
<pre><code>linux_logo [-h | -v ] [-a ] [ -b | -c] [-d] [-D file] [-e file] [-f] [-g | -l] [-k] [-i] [-p] [-s] [-u] [-x] [-y] [-o Num] [-t string] [-L num | NAME | list | random_xy] [-F format]</code></pre><h2>DESCRIPTION</h2>
<p><b>linux_logo</b> <small>is a program that generates a color ANSI picture of a penguin which</small> includes some system information obtained from the /proc filesystem.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>Show summary of options.</dd> 
<dt><b>-v</b></dt> 
<dd>Show version of program.</dd> 
<dt><b>-ascii -a</b></dt> 
<dd>Display the logo as monochrome ascii.</dd> 
<dt><b>-banner -b</b></dt> 
<dd>Display the banner-style logo.</dd> 
<dt><b>-classic -c</b></dt> 
<dd>Display the original penguin logo.</dd> 
<dt><b>-d</b></dt> 
<dd>Disable &quot;prettying&quot; of output</dd> 
<dt><b>-D filename</b></dt> 
<dd>Use logo from &quot;filename&quot;</dd> 
<dt><b>-e filename</b></dt> 
<dd>Use cpuinfo from &quot;filename&quot; for debugging purposes</dd> 
<dt><b>-f</b></dt> 
<dd>Force the screen clear before drawing the logo.</dd> 
<dt><b>-F STRING</b></dt> 
<dd>Use custom output STRING for sysinfo. See below for more info.</dd> 
<dt><b>-g</b></dt> 
<dd>Display only the system information.</dd> 
<dt><b>-i</b></dt> 
<dd>Ignore the ~/.linux_logo and /etc/linux_logo.conf config files</dd> 
<dt><b>-k</b></dt> 
<dd>Keep sysinfo flushed-left (non-centered)</dd> 
<dt><b>-l</b></dt> 
<dd>Display only the logo.</dd> 
<dt><b>-L ...</b></dt> 
<dd>Custom logo options. See LOGO SELECTION below</dd> 
<dt><b>-o Num</b></dt> 
<dd>Shift output Num spaces to the right</dd> 
<dt><b>-p</b></dt> 
<dd>Preserve cursor location</dd> 
<dt><b>-s</b></dt> 
<dd>Skip the BogoMips test [ speeds up display on non-Linux platforms ].</dd> 
<dt><b>-t string</b></dt> 
<dd>Display an arbitrary string</dd> 
<dt><b>-u</b></dt> 
<dd>Display the system uptime.</dd> 
<dt><b>-w val</b></dt> 
<dd>Set screen width to val</dd> 
<dt><b>-y</b></dt> 
<dd>Display the load average.  </dd>
</dl> <h2>PROCESSOR INFORMATION</h2> <h3>CPUINFO</h3>
<p>The cpuinfo supplied in <i>/proc/cpuinfo</i> is not always usable by <b>linux_logo.</b></p>
<p>If the cpuinfo for your microprocessor generates ugly output, send the output from your <i>/proc/cpuinfo</i> to the author.</p> <h3>FORMAT</h3>
<p>The format string special sequences start with # (use ## to print #). All other characters, except for \n, are printed as is.</p>

<table> <tr style="border-bottom-style: solid;"> <td>Seq</td> <td>Description</td> <td>Output</td> </tr> <tr> <td>##</td> <td></td> <td>#</td> </tr> <tr> <td>#B</td> <td>Bogomips</td> <td>374.37</td> </tr> <tr> <td>#C</td> <td>Compiled Date</td> <td>#47 Fri Jan 8 10:37:09 EST 1999</td> </tr> <tr> <td>#E</td> <td>User Text</td> <td>My Favorite Linux Distribution</td> </tr> <tr> <td></td> <td>Displayed with -t</td> </tr> <tr> <td>#H</td> <td>Hostname</td> <td>deranged</td> </tr> <tr> <td>#L</td> <td>Load average</td> <td>Load average 0.04, 0.01, 0.01</td> </tr> <tr> <td>#M</td> <td>Megahertz</td> <td>188Mhz</td> </tr> <tr> <td></td> <td>where supported</td> </tr> <tr> <td>#N</td> <td>Number of CPU's</td> <td>Two</td> </tr> <tr> <td>#O</td> <td>OS Name</td> <td>Linux</td> </tr> <tr> <td>#P</td> <td>Processor or Processors</td> <td>Processor</td> </tr> <tr> <td>#R</td> <td>Ram</td> <td>64M</td> </tr> <tr> <td></td> <td>in Megabytes</td> </tr> <tr> <td>#S</td> <td>Plural</td> <td>s</td> </tr> <tr> <td>#T</td> <td>Type of CPU</td> <td>K6</td> </tr> <tr> <td>#U</td> <td>Uptime</td> <td>Uptime 10 hours 59 minutes</td> </tr> <tr> <td>#V</td> <td>Version of OS</td> <td>2.2.0-pre5</td> </tr> <tr> <td>#X</td> <td>CPU Vendor</td> <td>AMD </td> </tr> <tr> <td>\\n</td> <td>carriage return</td> </tr>
</table>
<p>Notes:</p>
<ul> <li>The letter after the # must be capitalized.</li> <li>Options not available are silently ignored.</li> <li>Megahertz only available on some platforms and newer kernels.</li> <li>See <i>defaults.h</i> on how to have #N report in non-english numbers.</li> <li>Plural [#S] gives nothing if there is 1 cpu, gives 's' otherwise.</li> <li>The &quot;-y&quot; and &quot;-u&quot; [display uptime and load average] command line options don't affect the output if a custom format is used.</li>
</ul>
<p>The default banner format is:</p>
<p>&quot;#O Version #V, Compiled #C\n \ <br/> #N #M#X#T Processor#S, #R RAM, #B Bogomips Total\n \ <br/> #H\n&quot;</p>
<p>The default banner format displays the following on the author's computer:</p>
<table> <tr> <td style="text-align: center;">Linux Version 2.2.0-pre5, Compiled #47 Fri Jan 8 10:37:09 EST 1999</td> </tr> <tr> <td style="text-align: center;">One 188MHz AMD K6 Processor, 64M RAM, 374.37 Bogomips Total</td> </tr> <tr> <td style="text-align: center;">deranged</td> </tr>
</table><p>Another example would be:</p><p>linux_logo -F &quot;Redhat Linux 5.2\nKernel Version #V\n#U\n#L\n&quot;</p>
<p>which would display:</p>
<table> <tr> <td style="text-align: center;">Redhat Linux 5.2</td> </tr> <tr> <td style="text-align: center;">Kernel Version 2.2.0-pre5</td> </tr> <tr> <td style="text-align: center;">Uptime 11 hours 4 minutes</td> </tr> <tr> <td style="text-align: center;">Load average 0.00, 0.00, 0.00</td> </tr>
</table>
 <h3>LOGO SELECTION</h3>
<p>The -L command line option is used to choose which logo to use. </p>
<ul> <li>&quot;-L list&quot; will list all of the logos available</li> <li>&quot;-L NAME&quot; will display the logo with name NAME.</li> <li>&quot;-L NUM&quot; will display logo with number NUM (deprecated)</li> <li>&quot;-L random_xy&quot; will pick a logo at random, with criteria xy.  </li>
</ul>
<p> <br/> When you replace x with the letter: <br/> b : pick a random banner mode logo <br/> c : pick a random classic mode logo <br/> e : pick a logo from either banner or classic</p>

<p> <br/> When you replace y with the letter: <br/> a: pick a random ascii logo <br/> n: pick a non-ascii logo <br/> e: pick either type of logo</p>

<p> <br/> So to summarize: <br/> &quot;-L random_ba&quot; picks a random ascii banner, <br/> &quot;-L random_ce&quot; picks a random classic logo <br/> &quot;-L random_ee&quot; picks any logo, etc.</p>
 <h2>DEBIAN</h2>
<p>The Debian pre-packaged version of <b>linux_logo</b> includes the Debian logo in addition to the 'Classic' and 'Banner' logos. The Debian logo is the default logo unless one of the other logos is specified on the command line.</p> <h2>CONFIG FILES</h2>
<p><b>~/.linux_logo</b> and <b>/etc/linux_logo.conf</b> can be filled with command line options and will be parsed before the actual command line</p> <h2>SEE ALSO</h2>
<p><i>/usr/share/doc/linuxlogo/</i>, http://www.deater.net/weave</p> <h2>AUTHOR</h2>
<dl> 
<dt>Vince Weaver</dt> 
<dd>&lt;vince@deater.net&gt;.</dd>
</dl>
<p>This manual page was written by Steve Kostecke &lt;steve@debian.org&gt;, for the Debian GNU/Linux system.</p>
