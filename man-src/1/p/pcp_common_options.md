---
title: "pcp_common_options(1)"
name: "pcp_common_options"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pcp_common_options/"
description: "pcp_common_options – common options used in PCP commands"
---

<p>pcp_common_options – common options used in PCP commands</p> <h2>SYNOPSIS</h2>
<pre><code>pcp_command [option...]</code></pre><h2>DESCRIPTION</h2>
<p>There are some arguments common to all PCP commands. Most of these are for authentication and the rest are about verbose mode, debug message, and so on.</p> <h2>OPTIONS</h2>
<p><b>-h </b><b></b><i>hostname</i> <br/> <b>--host=</b><b></b><i>hostname</i></p>
<p>The host name of the machine on which the server is running. If the value begins with a slash, it is used as the directory for the Unix-domain socket.</p>
<p><b>-p </b><b></b><i>port</i> <br/> <b>--port=</b><b></b><i>port</i></p>
<p>The PCP port number (default:&quot;9898&quot;).</p>
<p><b>-U </b><b></b><i>username</i> <br/> <b>--username=</b><b></b><i>username</i></p>
<p>The user name for PCP authentication (default: OS user name).</p>
<p><b>-w</b> <br/> <b>--no-password</b></p>
<p>Never prompt for password (should happen automatically). And if a password is not available by a .pcppass file, the connection attempt will fail. This option can be useful in batch jobs and scripts where no user is present to enter a password.</p>
<p><b>-W</b> <br/> <b>--password</b></p>
<p>Force password prompt.</p>
<p><b>-d</b> <br/> <b>--debug</b></p>
<p>Enable debug message.</p>
<p><b>-v</b> <br/> <b>--verbose</b></p>
<p>Enable verbose output.</p>
<p><b>-V</b> <br/> <b>--version</b></p>
<p>Print the command version, then exit.</p>
<p><b>-?</b> <br/> <b>--help</b></p>
<p>Shows help for the command line arguments, then exit.</p> <h2>ENVIRONMENT</h2>
<p><b>PCPPASSFILE</b></p>
<p>Specifies the path to pcp password file.</p>
