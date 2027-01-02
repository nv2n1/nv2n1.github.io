---
title: "alt_getopt(1)"
name: "alt_getopt"
section: "1"
letter: "a"
url: "/docs/linux/man/1-alt_getopt/"
description: "alt_getopt – parse command options"
---

<p>alt_getopt – parse command options</p> <h2>SYNOPSIS</h2>
<pre><code> cmds=`alt_getopt opt1 action1 [opt2 action2...] -- "$@"`
 eval "$cmds"</code></pre><h2>DESCRIPTION</h2>
<p><b>alt_getopt</b> is a command options parser. It conforms to POSIX and supports long options, that is works the same way as <b><a href="/docs/linux/man/3-getopt_long/">getopt_long</a></b>(3) found in *BSD and GNU libc.</p> <h2>EXAMPLES</h2>
<p>The following shell script accepts the options: -v (or --verbose), -h (or --help), long option --fake without short synonym, --len accepting argument, -o (or --output) accepting argument, short options -f and -F without long synonyms etc. If option is applied, appropriate shell command is executed.</p>

<pre> #!/bin/sh
 help () { echo 'help here'; }
 process_args (){
   alt_getopt \
     'v|verbose' 'verbose=1' \
     'h help'    help \
     'fake'      fake_flag=1 \
     '=len'      len= \
     '=o output' output= \
     '=m msg'    &quot;msg=&quot; \
     'V version' &quot;echo 'alt_getopt-0-1-0'&quot; \
     f           'flag=1' \
     F           'flag=' \
     =n          number= \
     -- &quot;$@&quot;
 }
 cmds=`process_args &quot;$@&quot;`
 eval &quot;$cmds&quot;
 echo &quot;flag=$flag&quot;
 echo &quot;msg=$msg&quot;
 ...
</pre>
<p>Another way to handle options using alt_getopt.sh</p>

<pre>  #!/bin/sh
  . alt_getopt.sh
  help () {
    cat 1&gt;&amp;2 &lt;&lt;EOF
  demo_alt_getopt2.sh is a demo program for alt_getopt.sh
  OPTIONS:
  $help_msg
  EOF
  }
  # the third argument in add_arg function envocation is optional
  add_arg 'h help'    'help; exit 0' \
    '  -h|--help        display this help'
  add_arg 'v|version' &quot;echo 'demo_alt_getopt2.sh 0.1.0'&quot; \
    '  -v|--version     display version'
  add_arg '=o|output' &quot;output=&quot; \
    '  -o|--output      output file'
  process_args &quot;$@&quot;
  shift &quot;$shifts&quot;
  echo &quot;output=$output&quot;
</pre> <h2>HOME</h2>
<p>&lt;http://sourceforge.net/projects/runawk/&gt;</p> <h2>SEE ALSO <b><a href="/docs/linux/man/3-getopt/">getopt</a></b>(3) <b><a href="/docs/linux/man/3-getopt_long/">getopt_long</a></b>(3)</h2>
