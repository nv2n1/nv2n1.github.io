---
title: "cvssync(1)"
name: "cvssync"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cvssync/"
description: "cvssync – fetch CVS repository masters via rsync"
---

<p>cvssync – fetch CVS repository masters via rsync</p> <h2>SYNOPSIS</h2>
<pre><code>cvssync [-c] [-v] [-n] [-o outdir] [host-path module | cvsurl]</code></pre><h2>DESCRIPTION</h2>
<p>cvssync attempts to fetch a copy of a remote CVS repository into a local directory. All you have to tell it is the arguments you’re expected to hand CVS to perform a checkout of the remote.</p>
<p>Alternatively, you can give it a single argument in URL format, of the form cvs://&lt;host&gt;/&lt;path&gt;#&lt;module&gt;.</p>
<p>If a previous cvssync has been done into the directory, cvssync will do the least amount of file copying required to resynchronize the local copy with the remote. It relies on <a href="/docs/linux/man/1-rsync/">rsync</a>(1) to accomplish this.</p>
<p>cvssync knows about the site-structure idiosyncracies of some major CVS hosting sites and applies that knowledge so you don’t have to. Presently its rules are known good for SourceForge, Savannah, Sourceware, and Berlios. Its default method should work for many other sites. You can use the -v option to see what rsync command is actually generated in these cases.</p>
<p>Because cvssync uses rsync, you may need to have an ssh public key installed in an account on the target system for it to work. However, many CVS repositories are set up in a way that makes anonymous read-only rsync possible.</p>
<p>cvssync is an auxiliary tool issued with cvs-fast-export(1) in order to facilitate moving CVS repositories to version control systems that aren’t chipped out of flint. Of course, you can also use it for backups and other purposes.</p> <h2>OPTIONS</h2>
<p>-c</p>
<p>Create a mirror that you can do checkouts from. Normally this tool creates a <i>bare</i> mirror of the module masters you are interested in without creating a module subdirectory and CVSROOT. With this option, the created directory structure is changed to include an empty CVSROOT, and the masters go in a subdirectory named after the module. A cvs -d:local: co command can then be used to make a local checkout for inspection.</p>
<p>-n</p>
<p>Dry-run. Generate the commands that would be performed but do not execute them. Useful with -v.</p>
<p>-o</p>
<p>Set the name of the output directory. The default is to use the module name.</p>
<p>-v</p>
<p>Verbose. Show subcommands as they are being executed.</p> <h2>DISAMBIGUATION</h2>
<p>There is another program called <i>cvsync</i> for making live mirrors; this is not it. One important difference is that cvsync requires a dedicated service daemon, cvsyncd, to be running on the CVS host; it’s not designed for ad-hoc fetches from random hosting sites.</p>
<p>There is a program called <i>cvssuck</i> roughly equivalent to cvssync. It has the advantage that it grabs the master files using CVS client commands, so rsync access is not required. It has the disadvantage that because of bugs in CVS itself, it may mangle repository metadata on the way through. The author warns &quot;However it is inefficient and not perfect because cvs client/server protocol is not designed for mirroring.&quot; Heed this warning; do not use cvssuck except as a last resort.</p> <h2>EXAMPLES</h2>
<p>Note that these examples may become obsolete as CVS repositories are decommissioned. They are meant to illustrate usage patterns.</p>
<p>cvssync cvs.sourceforge.net:/cvsroot/rfk robotfindskitten</p>
<p>Fetch the Robot Finds Kitten project from Sourceforge</p>
<p>cvssync rfk.cvs.sourceforge.net:/cvsroot/rfk robotfindskitten</p>
<p>Using the full Sourceforge pseudo-hostname also works.</p>
<p>cvssync anonymous@rfk.cvs.sourceforge.net:/cvsroot/rfk robotfindskitten</p>
<p>Any login credential is ignored.</p>
<p>cvssync rfk.cvs.sourceforge.net:/rfk robotfindskitten</p>
<p>The leading /cvsroot on a SourceForge path can be omitted.</p>
<p>cvssync cvs://cvs.sourceforge.net/rfk#robotfindskitten</p>
<p>Same fetch using the URL argument style.</p>
<p>cvssync anonymous@cvs.savannah.gnu.org:/sources/groff groff</p>
<p>Fetch the groff project repository from Savannah</p>
<p>cvssync cvs.savannah.gnu.org:/groff groff</p>
<p>Login credential and leading /sources can be omitted on Savannah.</p>
<p>cvssync cvs://cvs.savannah.gnu.org/groff#groff</p>
<p>Same fetch using the URL argument style.</p>
<p>cvssync cvs:///home/user/foo#bar</p>
<p>Copy module bar from a local CVS repository foo.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to Eric S. Raymond &lt;esr@thyrsus.com&gt;. The project page is at http://catb.org/~esr/cvs-fast-export</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-rsync/">rsync</a>(1), <a href="/docs/linux/man/1-rcs/">rcs</a>(1), <a href="/docs/linux/man/1-cvs/">cvs</a>(1), cvs-fast-export(1).</p>
