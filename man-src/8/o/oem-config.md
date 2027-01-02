---
title: "oem-config(8)"
name: "oem-config"
section: "8"
letter: "o"
url: "/docs/linux/man/8-oem-config/"
description: "ubiquity – install Ubuntu from a live CD"
---

<p><code>ubiquity</code> – install Ubuntu from a live CD</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>ubiquity</code></td> <td>[<code>--desktop</code> <var>file</var>] [<code>--debug</code>] [<code>--pdb</code>] [<code>--cdebconf</code>] [<code>--automatic</code>] [<code>--only</code>] [<code>--query</code>] [<var>frontend</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>ubiquity</code> is a graphical installer for Ubuntu, written largely in Python, using <code>debian-installer</code> (<code>d-i</code>) as a backend for many of its functions. It is normally invoked from a desktop icon, and presents a &quot;wizard&quot;-style graphical user interface. <code>ubiquity</code> must be run as root, and will escalate privileges for itself using <code>gksudo</code>, <code>kdesu</code>, <code>kdesudo</code>, or <code>sudo</code> as appropriate.</p>
<p><code>ubiquity</code> has multiple frontends, including one written using GTK+ (<code>gtk_ui</code>) and one written for KDE (<code>kde_ui</code>). The first non-option argument, if any, is interpreted as the name of the frontend to use.</p>
<p>The following options are available:</p>
<dl> 
<dt><code>--desktop</code> <var>file</var></dt> 
<dd>This option is passed through to <code>gksudo</code> to provide a better description for its privilege-escalation message. It is only relevant when using the <code>gtk_ui</code> frontend.</dd> 
<dt><code>-d</code>, <code>--debug</code></dt> 
<dd>Run in debugging mode, sending verbose information to /var/log/installer/debug that may be useful to developers. (The /var/log/syslog file is usually required in any case, along with /var/log/partman in the case of problems related to partitioning.) <i>Note that passwords will be logged in debugging mode!</i></dd> 
<dt><code>--pdb</code></dt> 
<dd>Drop into the Python debugger in the event of a crash. Only effective if <code>ubiquity</code> is being run from a terminal.</dd> 
<dt><code>--cdebconf</code></dt> 
<dd>Use <code>cdebconf</code> instead of the traditional Perl <code>debconf</code> implementation. In future this may provide enough memory efficiency benefits to be made the default, but for now it is not really worthwhile and is therefore for experimental use only.</dd> 
<dt><code>--automatic</code></dt> 
<dd>Skip over questions that have been pre-answered by use of a preseed file. This is useful for unattended installations.</dd> 
<dt><code>--only</code></dt> 
<dd>Tell <code>ubiquity</code> that it is the only desktop program running so that it can customize its user interface to better suit a minimal environment. This allows the installer to be run standalone, reducing memory requirements.</dd> 
<dt><code>--query</code></dt> 
<dd>Print the frontend that would be used and then exit.</dd>
</dl> <h2>AUTHORS</h2>
<p>Ubiquity was formerly known as &quot;Espresso&quot;, and originally as &quot;Ubuntu Express&quot;, which is written and maintained by Javier Carranza ⟨javier.carranza@interactors.coop⟩ and Juanje Ojeda Croissier ⟨juanje@interactors.coop⟩. This version draws on the work done on Ubuntu Express, but was renamed to avoid confusion, to reduce awkward branding considerations, and because Ubiquity concentrates on reusing <code>debian-installer</code> code and reducing duplicated translation and branding work as much as possible. Ubiquity has now substantially diverged from Ubuntu Express and is an independent project.</p>
<p><code>ubiquity</code> was mainly developed by Colin Watson ⟨cjwatson@ubuntu.com⟩ and Evan Dandrea ⟨ev@ubuntu.com⟩, with contributions from many others.</p>
<p>The <code>mythbuntu_ui</code> frontend was developed by Mario Limonciello ⟨superm1@ubuntu.com⟩.</p>
