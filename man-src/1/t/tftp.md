---

title: "tftp(1)"
name: "tftp"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tftp/"
description: "tftp – IPv4 Trivial File Transfer Protocol client"
---

<p><b>tftp</b> - IPv4 Trivial File Transfer Protocol client</p> <h2>SYNOPSIS</h2>
<pre><code>tftp [ options... ] [host [port]] [-c command]</code></pre><h2>DESCRIPTION</h2>
<p><b>tftp</b> is a client for the Trivial file Transfer Protocol, which can be used to transfer files to and from remote machines, including some very minimalistic, usually embedded, systems. The remote <i>host</i> may be specified on the command line, in which case <b>tftp</b> uses <i>host</i> as the default host for future transfers (see the <b>connect</b> command below.)</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-4</b></dt> 
<dd>Connect with IPv4 only, even if IPv6 support was compiled in.</dd> 
<dt><b>-6</b></dt> 
<dd>Connect with IPv6 only, if compiled in.</dd> 
<dt><b>-c</b> <i>command</i></dt> 
<dd>Execute <i>command</i> as if it had been entered on the tftp prompt. Must be specified last on the command line.</dd> 
<dt><b>-l</b></dt> 
<dd>Default to literal mode. Used to avoid special processing of ':' in a file name.</dd> 
<dt><b>-m</b> <i>mode</i></dt> 
<dd>Set the default transfer mode to <i>mode</i>. This is usually used with -c.</dd> 
<dt><b>-R</b> <i>port:port</i></dt> 
<dd>Force the originating port number to be in the specified range of port numbers.</dd> 
<dt><b>-v</b></dt> 
<dd>Default to verbose mode.</dd> 
<dt><b>-V</b></dt> 
<dd>Print the version number and configuration to standard output, then exit gracefully.</dd>
</dl> <h2>COMMANDS</h2>
<p>Once <b>tftp</b> is running, it issues the prompt <b>tftp&gt;</b> and recognizes the following commands:</p>
<dl> 
<dt><b>?</b> <i>command-name...</i></dt> 
 
<dt><b>help</b> <i>command-name...</i></dt> 
<dd>Print help information</dd> 
<dt><b>ascii</b></dt> 
<dd>Shorthand for <b>mode ascii</b>.</dd> 
<dt><b>binary</b></dt> 
<dd>Shorthand for <b>mode binary</b>.</dd> 
<dt><b>connect</b> <i>host [port]</i></dt> 
<dd>Set the <i>host</i> (and optionally <i>port</i>) for transfers. Note that the TFTP protocol, unlike the FTP protocol, does not maintain connections between transfers; thus, the <b>connect</b> command does not actually create a connection, but merely remembers what host is to be used for transfers. You do not have to use the <b>connect</b> command; the remote host can be specified as part of the <b>get</b> or <b>put</b> commands.</dd> 
<dt><b>get</b> <i>file</i></dt> 
 
<dt><b>get</b> <i>remotefile localfile</i></dt> 
 
<dt><b>get</b> <i>file1 file2 file3...</i></dt> 
<dd>Get a file or set of files from the specified sources. A remote filename can be in one of two forms: a plain filename on the remote host, if the host has already been specified, or a string of the form <i>host:filename</i> to specify both a host and filename at the same time. If the latter form is used, the last hostname specified becomes the default for future transfers. Enable <b>literal</b> mode to prevent special treatment of the ':' character (e.g. C:\dir\file).</dd> 
<dt><b>literal</b></dt> 
<dd>Toggle literal mode. When set, this mode prevents special treatment of ':' in filenames.</dd> 
<dt><b>mode</b> <i>transfer-mode</i></dt> 
<dd>Specify the mode for transfers; <i>transfer-mode</i> may be one of <b>ascii</b> (or <b>netascii</b>) or <b>binary</b> (or <b>octet</b>.) The default is <b>ascii</b>.</dd> 
<dt><b>put</b> <i>file</i></dt> 
 
<dt><b>put</b> <i>localfile remotefile</i></dt> 
 
<dt><b>put</b> <i>file1 file2 file3... remote-directory</i></dt> 
<dd>Put a file or set of files to the specified remote file or directory. The destination can be in one of two forms: a filename on the remote host, if the host has already been specified, or a string of the form <i>host:filename</i> to specify both a host and filename at the same time. If the latter form is used, the hostname specified becomes the default for future transfers. If the remote-directory form is used, the remote host is assumed to be a UNIX system or another system using <b>/</b> as directory separator. Enable <b>literal</b> mode to prevent special treatment of the ':' character (e.g. C:\dir\file).</dd> 
<dt><b>quit</b></dt> 
<dd>Exit <b>tftp</b>. End-of-file will also exit.</dd> 
<dt><b>rexmt</b> <i>retransmission-timeout</i></dt> 
<dd>Set the per-packet retransmission timeout, in seconds.</dd> 
<dt><b>status</b></dt> 
<dd>Show current status.</dd> 
<dt><b>timeout</b> <i>total-transmission-timeout</i></dt> 
<dd>Set the total transmission timeout, in seconds.</dd> 
<dt><b>trace</b></dt> 
<dd>Toggle packet tracing (a debugging feature.)</dd> 
<dt><b>verbose</b></dt> 
<dd>Toggle verbose mode.</dd>
</dl> <h2>NOTES</h2>
<p>The TFTP protocol provides no provisions for authentication or security. Therefore, the remote server will probably implement some kinds of access restriction or firewalling. These access restrictions are likely to be site- and server-specific.</p> <h2>AUTHOR</h2>
<p>This version of <b>tftp</b> is maintained by H. Peter Anvin &lt;hpa@zytor.com&gt;. It was derived from, but has substantially diverged from, an OpenBSD source base, with added patches by Markus Gutschke and Gero Kulhman.</p> <h2>SEE ALSO</h2>
<p><b>tftpd</b>(8).</p>
