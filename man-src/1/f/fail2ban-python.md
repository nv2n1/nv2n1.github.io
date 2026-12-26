---
title: "fail2ban-python(1)"
name: "fail2ban-python"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fail2ban-python/"
description: "fail2ban-python – a helper for Fail2Ban to assure that the same Python is used"
---

<p>fail2ban-python – a helper for Fail2Ban to assure that the same Python is used</p> <h2>DESCRIPTION</h2>
<p>usage: fail2ban-python [option] ... [-c cmd | <b>-m</b> mod | file | <b>-]</b> [arg] ... Options (and corresponding environment variables): <b>-b</b> : issue warnings about str(bytes_instance), str(bytearray_instance)</p>
<dl> 
 
<dd>and comparing bytes/bytearray with str. (<b>-bb</b>: issue errors)</dd>
</dl>
<p><b>-B</b> : don't write .pyc files on import; also PYTHONDONTWRITEBYTECODE=x <b>-c</b> cmd : program passed in as string (terminates option list) <b>-d</b> : turn on parser debugging output (for experts only, only works on</p>
<dl> 
 
<dd>debug builds); also PYTHONDEBUG=x</dd>
</dl>
<p><b>-E</b> : ignore PYTHON* environment variables (such as PYTHONPATH) <b>-h</b> : print this help message and exit (also -? or <b>--help</b>) <b>-i</b> : inspect interactively after running script; forces a prompt even</p>
<dl> 
 
<dd>if stdin does not appear to be a terminal; also PYTHONINSPECT=x</dd>
</dl>
<p><b>-I</b> : isolate Python from the user's environment (implies <b>-E</b> and <b>-s</b>) <b>-m</b> mod : run library module as a script (terminates option list) <b>-O</b> : remove assert and __debug__-dependent statements; add .opt-1 before</p>
<dl> 
 
<dd>.pyc extension; also PYTHONOPTIMIZE=x</dd>
</dl>
<p><b>-OO</b> : do <b>-O</b> changes and also discard docstrings; add .opt-2 before</p>
<dl> 
 
<dd>.pyc extension</dd>
</dl>
<p><b>-P</b> : don't prepend a potentially unsafe path to sys.path <b>-q</b> : don't print version and copyright messages on interactive startup <b>-s</b> : don't add user site directory to sys.path; also PYTHONNOUSERSITE <b>-S</b> : don't imply 'import site' on initialization <b>-u</b> : force the stdout and stderr streams to be unbuffered;</p>
<dl> 
 
<dd>this option has no effect on stdin; also PYTHONUNBUFFERED=x</dd>
</dl>
<p><b>-v</b> : verbose (trace import statements); also PYTHONVERBOSE=x</p>
<dl> 
 
<dd>can be supplied multiple times to increase verbosity</dd>
</dl>
<p><b>-V</b> : print the Python version number and exit (also <b>--version</b>)</p>
<dl> 
 
<dd>when given twice, print more information about the build</dd>
</dl>
<p><b>-W</b> arg : warning control; arg is action:message:category:module:lineno</p>
<dl> 
 
<dd>also PYTHONWARNINGS=arg</dd>
</dl>
<p><b>-x</b> : skip first line of source, allowing use of non-Unix forms of #!cmd <b>-X</b> opt : set implementation-specific option <b>--check-hash-based-pycs</b> always|default|never:</p>
<dl> 
 
<dd>control how Python invalidates hash-based .pyc files</dd>
</dl>
<p><b>--help-env</b> : print help about Python environment variables and exit <b>--help-xoptions</b> : print help about implementation-specific <b>-X</b> options and exit <b>--help-all</b> : print complete help information and exit Arguments: file : program read from script file - : program read from stdin (default; interactive mode if a tty) arg ...: arguments passed to program in sys.argv[1:]</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-fail2ban-client/">fail2ban-client</a>(1)</p>
