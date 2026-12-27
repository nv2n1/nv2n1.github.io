---
title: "fossil(1)"
name: "fossil"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fossil/"
description: "fossil – Distributed Version Control System"
---

<p>fossil – Distributed Version Control System</p> <h2>SYNOPSIS</h2>
<pre><code>fossil help
fossil help COMMAND
fossil COMMAND [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>Fossil is a distributed version control system (DVCS) with built-in forum, wiki, ticket tracker, CGI/HTTP interface, and HTTP server.</p>
 <h2>Common COMMANDs:</h2>
<p>add cherrypick grep push sync <br/> addremove clean help rebuild tag <br/> all clone info remote timeline <br/> amend commit init repack tree <br/> annotate dbstat ls revert ui <br/> bisect delete merge rm undo <br/> blame describe merge-base settings unversioned <br/> branch diff mv sql update <br/> cat extras open ssl-config version <br/> changes finfo patch stash xdiff <br/> chat gdiff pull status</p>
 <h2>FEATURES</h2>
<p>Features as described on the fossil home page.</p>

<p>1. <b>Integrated Bug Tracking, Wiki, Forum, and Technotes</b> - In addition to doing distributed version control like Git and Mercurial, Fossil also supports bug tracking, wiki, forum, and technotes.</p>

<p>2. <b>Built-in Web Interface</b> - Fossil has a built-in and intuitive web interface that promotes project situational awareness. Type &quot;fossil ui&quot; and Fossil automatically opens a web browser to a page that shows detailed graphical history and status information on that project.</p>

<p>3. <b>Self-Contained</b> - Fossil is a single self-contained stand-alone executable. To install, simply download a precompiled binary for Linux, Mac, OpenBSD, or Windows and put it on your $PATH. Easy-to-compile source code is available for users on other platforms.</p>

<p>4. <b>Simple Networking</b> - No custom protocols or TCP ports. Fossil uses plain old HTTP (or HTTPS or SSH) for all network communications, so it works fine from behind restrictive firewalls, including proxies. The protocol is bandwidth efficient to the point that Fossil can be used comfortably over dial-up or over the exceedingly slow Wifi on airliners.</p>

<p>5. <b>CGI/SCGI Enabled</b> - No server is required, but if you want to set one up, Fossil supports four easy server configurations.</p>

<p>6. <b>Autosync</b> - Fossil supports &quot;autosync&quot; mode which helps to keep projects moving forward by reducing the amount of needless forking and merging often associated with distributed projects.</p>

<p>7. <b>Robust &amp; Reliable</b> - Fossil stores content using an enduring file format in an SQLite database so that transactions are atomic even if interrupted by a power loss or system crash. Automatic self-checks verify that all aspects of the repository are consistent prior to each commit.</p>

<p>8. <b>Free and Open-Source</b> - Uses the 2-clause BSD license.</p>
 <h2>DOCUMENTATION</h2>
<p>https://fossil-scm.org/ <br/> <b>fossil</b> <i>ui</i></p>
