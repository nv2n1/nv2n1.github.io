---
title: "cwgen(1)"
name: "cwgen"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cwgen/"
description: "cwgen – generate groups of random characters for Morse code practice"
---

<p>cwgen – generate groups of random characters for Morse code practice</p> <h2>SYNOPSIS</h2>
<p>cwgen [-g --groups=groups] [-n --groupsize=groupsize] [-n --groupsize=group_min-group_max] [-r --repeat=repeat] [-x --limit=limit] [-c --charset=charset] [-h --help] [-V --version]</p><p>cwgen installed on GNU/Linux systems understands both short form and long form command line options. cwgen installed on other operating systems may understand only the short form options.</p><p>Options may be predefined in the environment variable CWGEN_OPTIONS. If defined, these options are used first; command line options take precedence.</p><h2>DESCRIPTION</h2>
<p><b>cwgen</b> provides a simple method to generate groups of random characters for use as input into <b>cw</b>. Command line options control the group size, number of groups, and character set from which the random characters are selected.</p> <h3>COMMAND LINE OPTIONS</h3>
<p><b>cwgen</b> understands the following command line options. The long form options may not be available in non-LINUX versions.</p>
<dl> 
<dt><i>-g, --groups</i></dt> 
<dd>Specifies the number of groups of random characters to generate. The default value is 128.</dd> 
<dt><i>-n, --groupsize</i></dt> 
<dd>Specifies either the number of random characters in each group, if a single value is given, or a range for the number of random characters in each group if a dash-separated pair of values is given. If a range is given, <b>cwgen</b> generates groups sized randomly between 'group_min' and 'group_max'. The default value is 5.</dd> 
<dt><i>-r, --repeat</i></dt> 
<dd>Specifies the number of times to repeat each group. The default value is 0, indicating that each group is printed just once.</dd> 
<dt><i>-x, --limit</i></dt> 
<dd>Specifies an upper limit on the number of characters printed. This option is useful when using random group sizes, to ensure a given amount of practice text. The default value is 0, indicating no upper limit on the number of characters printed.</dd> 
<dt><i>-c, --charset</i></dt> 
<dd>Defines the character set from which the random characters are selected. The default value is 'ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789'.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Generate 20 groups of 10 characters from the set EISH5, and sound them as Morse code. Both short-form and long-form option examples are shown:</p>
<dl> 
 
<dd>cwgen -g 20 -n 10 -c &quot;EISH5&quot; | cw -w 25 -t 850</dd> 
 
<dd>cwgen --groups=20 --groupsize=10 --charset=&quot;EISH5&quot; | cw --wpm=25 --tone=850</dd>
</dl> <h2>SEE ALSO</h2>
<p>Man pages for <b>cw</b>(7,LOCAL), <b>libcw</b>(3,LOCAL), <b>cw</b>(1,LOCAL), <b>cwcp</b>(1,LOCAL), and <b>xcwcp</b>(1,LOCAL).</p>
