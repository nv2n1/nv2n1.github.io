---
title: "rancid_par(1)"
name: "rancid_par"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rancid_par/"
description: "rancid_par – parallel command processing"
---

<p>rancid_par – parallel command processing</p> <h2>SYNOPSIS</h2>
<pre><code>rancid_par [-FHdefiqx] [-c command] [-l logfile] [-n #] [-p #] [file [file...]]</code></pre><h2>DESCRIPTION</h2>
<p><b>rancid_par</b> takes a list of files to run a command on. The first line of each file begins with a colon (:) or a pound-sign (#). If a colon, the remainder of the line is a command to run for each of the subsequent lines. If a pound-sign, then each subsequent line is a (self-contained) command, unless the <b>-c</b> option was specified, in which case the lines become the arguments replacing the braces ({}s) in the <b>-c</b> argument.</p>
<p>The input file may also be specified on stdin, in the format as previously described.</p>
<p>In each of the cases where the lines of the file, following the first, are not commands (ie: colon or -c), instances of open-close braces ({}) in the command will be replaced by these values.</p>
<p>For example, an inputfile whose contents is:</p>
<p>	: echo {} <br/> a <br/> b <br/> c</p>
<p>run with <b>rancid_par</b> like so:</p>
<p>	%rancid_par -q inputfile</p>
<p>will produce the following output (order will vary):</p>
<p>	b <br/> a <br/> c</p>
<p>The command-line options are as follows:</p>
<dl> 
<dt><b>-F</b></dt> 
<dd>Omit the footer that normally follows the output of each job.</dd> 
<dt><b>-H</b></dt> 
<dd>Omit the header that normally precedes the output of each job.</dd> 
<dt><b>-c</b></dt> 
<dd>Command to be run on each of the arguments following the command-line options, where the first line of the input file(s) begins with a pound-sign (#).</dd> 
<dt><b>-d</b></dt> 
<dd>Print debugging information on standard error (stderr). Repeat the option up to three times for more verbosity.</dd> 
<dt><b>-e</b></dt> 
<dd>Split args by spaces, rather than using sh -c. Note: <b>-e</b> is incompatible with the <b>-i</b> option.</dd> 
<dt><b>-f</b></dt> 
<dd>No input file or STDIN, just run a quantity of the command specified with -c.</dd> 
<dt><b>-i</b></dt> 
<dd>Run commands interactively through (multiple) <b><a href="/docs/linux/man/1-xterm/">xterm</a></b>(1) processes.</dd> 
<dt><b>-l</b></dt> 
<dd>Prefix of logfile name, as in prefix.N where N is the <b>rancid_par</b> process number ([0..]). <p>Default: par.log.&lt;time&gt;.[0..]</p> </dd> 
<dt><b>-n N</b></dt> 
<dd>Number of simultaneous processes. <p>Default: 3</p> </dd> 
<dt><b>-p N</b></dt> 
<dd>Pause N seconds between running commands.</dd> 
<dt><b>-q</b></dt> 
<dd>Quiet mode. Omit the typical processing logs and do not create the log files from -l, instead the children inherit stdout and stderr from <b>rancid_par.</b> <b>-q</b> is mutually exclusive with the <b>-x</b> and <b>-l</b> options and the option appearing last will take precedence.</dd> 
<dt><b>-x</b></dt> 
<dd>View rancid_par logs in real-time via an <b><a href="/docs/linux/man/1-xterm/">xterm</a></b>(1).</dd>
</dl> <h2>FILES</h2>
<pre><i>par.log.T.N</i> Log file; where T is the current time in seconds since the
epoch and N is the rancid_par process number ([0..]).</pre> <h2>HISTORY</h2>
<p><b>rancid_par</b> was ported from the perl version. It differs in the following manner:</p>

<dl> 
<dt>A)</dt> 
<dd>If <b>rancid_par</b> receives a HUP/INT/TERM/QUIT signal, it does not print the commands that will not be run.  </dd> 
<dt>B)</dt> 
<dd>If <b>rancid_par</b> received a HUP/INT/TERM/QUIT signal, it does not exit immediately after sending kill to running jobs. it waits for them to exit so that they are cleaned-up properly. If a second signal is received, it dies immediately.  </dd>
</dl>
