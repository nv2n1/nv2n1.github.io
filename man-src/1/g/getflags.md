---
title: "getflags(1)"
name: "getflags"
section: "1"
letter: "g"
url: "/docs/linux/man/1-getflags/"
description: "getflags, usage – command-line parsing for shell scripts"
---

<p>getflags, usage – command-line parsing for shell scripts</p> <h2>SYNOPSIS</h2>
<p>getflags $*</p><p>usage [ progname ]</p><h2>DESCRIPTION</h2>
<p><i>Getflags</i> parses the options in its command-line arguments according to the environment variable <b>$flagfmt</b>. This variable should be a list of comma-separated options. Each option can be a single letter, indicating that it does not take arguments, or a letter followed by the space-separated names of its arguments. <i>Getflags</i> prints an <i><a href="/docs/linux/man/1-rc/">rc</a></i>(1) script on standard output which initializes the environment variable <b>$flag</b><i>x</i> for every option mentioned in <b>$flagfmt</b>. If the option is not present on the command-line, the script sets that option's flag variable to an empty list. Otherwise, the script sets that option's flag variable with a list containing the option's arguments or, if the option takes no arguments, with the string <b>1</b>. The script also sets the variable <b>$*</b> to the list of arguments following the options. The final line in the script sets the <b>$status</b> variable, to the empty string on success and to the string <b>usage</b> when there is an error parsing the command line.</p>
<p><i>Usage</i> prints a usage message to standard error. It creates the message using <b>$flagfmt</b>, as described above, <b>$args</b>, which should contain the string to be printed explaining non-option arguments, and <b>$0</b>, the program name (see <i><a href="/docs/linux/man/1-rc/">rc</a></i>(1)). If run under <i><a href="/docs/linux/man/1-sh/">sh</a></i>(1), which does not set <b>$0</b>, the program name must be given explicitly on the command line.</p> <h2>EXAMPLE</h2>
<p>Parse the arguments for <i>leak</i>(1):</p>
<dl> 
 
<dd> <pre>flagfmt='b,s,f binary,r res,x width'
args='name | pid list'
if(! ifs=() eval `{getflags $*} || ~ $#* 0){
	usage
	exit usage
}
    </pre> </dd>
</dl> <h2>SOURCE</h2>
<p><b>/src/cmd/getflags.c</b> <br/> <b>/src/cmd/usage.c</b></p> <h2>SEE ALSO</h2>
<p><i>arg</i>(3)</p>
