---
title: "parallel-rsync(1)"
name: "parallel-rsync"
section: "1"
letter: "p"
url: "/docs/linux/man/1-parallel-rsync/"
description: "parallel-rsync – parallel file sync program"
---

<p>parallel-rsync – parallel file sync program</p>

 <h2>SYNOPSIS</h2>
<pre><code>parallel-rsync [-vAraz] [-h hosts_file] [-H [user@]host[:port]] [-l user] [-p par] [-o outdir] [-e errdir] [-t timeout] [-O options] [-x args] [-X arg] [-S args] local ... remote</code></pre><h2>DESCRIPTION</h2>
<p><b>parallel-rsync</b> is a program for copying files in parallel to a number of hosts using the popular <b>rsync</b> program. It provides features such as passing a password to ssh, saving output to files, and timing out.</p>

 <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b><i> host_file</i></dt> 
 
<dt><b>--hosts</b><i> host_file</i></dt> 
<dd>Read hosts from the given <i>host_file</i>. Lines in the host file are of the form [<i>user</i>@]<i>host</i>[:<i>port</i>] and can include blank lines and comments (lines beginning with &quot;#&quot;). If multiple host files are given (the <b>-h</b> option is used more than once), then parallel-rsync behaves as though these files were concatenated together. If a host is specified multiple times, then parallel-rsync will connect the given number of times.  </dd> 
<dt><b>-H</b></dt> 
<dd>[<i>user</i>@]<i>host</i>[:<i>port</i>]</dd> 
<dt><b>--host</b></dt> 
<dd>[<i>user</i>@]<i>host</i>[:<i>port</i>]</dd> 
<dt><b>-H</b></dt> 
<dd>&quot;[<i>user</i>@]<i>host</i>[:<i>port</i>] [ [<i>user</i>@]<i>host</i>[:<i>port</i> ] ... ]&quot;</dd> 
<dt><b>--host</b></dt> 
<dd>&quot;[<i>user</i>@]<i>host</i>[:<i>port</i>] [ [<i>user</i>@]<i>host</i>[:<i>port</i> ] ... ]&quot;</dd>
<dd>Add the given host strings to the list of hosts. This option may be given multiple times, and may be used in conjunction with the <b>-h</b> option.  </dd></dl>
<dl> 
<dt><b>-l</b><i> user</i></dt> 
 
<dt><b>--user</b><i> user</i></dt> 
<dd>Use the given username as the default for any host entries that don't specifically specify a user.  </dd> 
<dt><b>-p</b><i> parallelism</i></dt> 
 
<dt><b>--par</b><i> parallelism</i></dt> 
<dd>Use the given number as the maximum number of concurrent connections.  </dd> 
<dt><b>-t</b><i> timeout</i></dt> 
 
<dt><b>--timeout</b><i> timeout</i></dt> 
<dd>Make connections time out after the given number of seconds. With a value of 0, parallel-rsync will not timeout any connections.  </dd> 
<dt><b>-o</b><i> outdir</i></dt> 
 
<dt><b>--outdir</b><i> outdir</i></dt> 
<dd>Save standard output to files in the given directory. Filenames are of the form [<i>user</i>@]<i>host</i>[:<i>port</i>][.<i>num</i>] where the user and port are only included for hosts that explicitly specify them. The number is a counter that is incremented each time for hosts that are specified more than once.  </dd> 
<dt><b>-e</b><i> errdir</i></dt> 
 
<dt><b>--errdir</b><i> errdir</i></dt> 
<dd>Save standard error to files in the given directory. Filenames are of the same form as with the <b>-o</b> option.  </dd> 
<dt><b>-x</b><i> args</i></dt> 
 
<dt><b>--extra-args</b><i> args</i></dt> 
<dd>Passes extra rsync command-line arguments (see the <b><a href="/docs/linux/man/1-rsync/">rsync</a></b>(1) man page for more information about rsync arguments). This option may be specified multiple times. The arguments are processed to split on whitespace, protect text within quotes, and escape with backslashes. To pass arguments without such processing, use the <b>-X</b> option instead.  </dd> 
<dt><b>-X</b><i> arg</i></dt> 
 
<dt><b>--extra-arg</b><i> arg</i></dt> 
<dd>Passes a single rsync command-line argument (see the <b><a href="/docs/linux/man/1-rsync/">rsync</a></b>(1) man page for more information about rsync arguments). Unlike the <b>-x</b> option, no processing is performed on the argument, including word splitting. To pass multiple command-line arguments, use the option once for each argument.  </dd> 
<dt><b>-O</b><i> options</i></dt> 
 
<dt><b>--options</b><i> options</i></dt> 
<dd>SSH options in the format used in the SSH configuration file (see the <b><a href="/docs/linux/man/5-ssh_config/">ssh_config</a></b>(5) man page for more information). This option may be specified multiple times.  </dd> 
<dt><b>-A</b></dt> 
 
<dt><b>--askpass</b></dt> 
<dd>Prompt for a password and pass it to ssh. The password may be used for either to unlock a key or for password authentication. The password is transferred in a fairly secure manner (e.g., it will not show up in argument lists). However, be aware that a root user on your system could potentially intercept the password.  </dd> 
<dt><b>-v</b></dt> 
 
<dt><b>--verbose</b></dt> 
<dd>Include error messages from rsync with the <b>-i</b> and <b>-e</b> options.  </dd> 
<dt><b>-r</b></dt> 
 
<dt><b>--recursive</b></dt> 
<dd>Recursively copy directories.  </dd> 
<dt><b>-a</b></dt> 
 
<dt><b>--archive</b></dt> 
<dd>Use rsync archive mode (rsync's -a option).  </dd> 
<dt><b>-z</b></dt> 
 
<dt><b>--compress</b></dt> 
<dd>Use rsync compression.  </dd> 
<dt><b>-S</b><i> args</i></dt> 
 
<dt><b>--ssh-args</b><i> args</i></dt> 
<dd>Passes extra SSH command-line arguments (see the <b><a href="/docs/linux/man/1-ssh/">ssh</a></b>(1) man page for more information about SSH arguments). The given value is appended to the ssh command (rsync's -e option) without any processing.      </dd>
</dl> <h2>TIPS</h2>
<p>The ssh_config file can include an arbitrary number of Host sections. Each host entry specifies ssh options which apply only to the given host. Host definitions can even behave like aliases if the HostName option is included. This ssh feature, in combination with parallel-ssh host files, provides a tremendous amount of flexibility.</p>

 <h2>EXIT STATUS</h2>
<p>The exit status codes from parallel-rsync are as follows:</p>

<dl> 
<dt><b>0</b></dt> 
<dd>Success  </dd> 
<dt><b>1</b></dt> 
<dd>Miscellaneous error  </dd> 
<dt><b>2</b></dt> 
<dd>Syntax or usage error  </dd> 
<dt><b>3</b></dt> 
<dd>At least one process was killed by a signal or timed out.  </dd> 
<dt><b>4</b></dt> 
<dd>All processes completed, but at least one rsync process reported an error (exit status other than 0).   </dd>
</dl> <h2>AUTHORS</h2>
<p>Written by Brent N. Chun &lt;bnc@theether.org&gt; and Andrew McNabb &lt;amcnabb@mcnabbs.org&gt;.</p>
<p>https://github.com/lilydjwg/parallel-ssh</p>

 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-rsync/">rsync</a></b>(1), <b><a href="/docs/linux/man/1-ssh/">ssh</a></b>(1), <b><a href="/docs/linux/man/5-ssh_config/">ssh_config</a>(5),</b> <b>parallel-ssh</b>(1), <b>parallel-rsync</b>(1), <b>parallel-slurp</b>(1), <b>parallel-nuke</b>(1),</p>
