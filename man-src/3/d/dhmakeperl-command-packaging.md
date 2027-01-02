---
title: "DhMakePerl::Command::Packaging(3)"
name: "dhmakeperl-command-packaging"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dhmakeperl-command-packaging/"
description: "DhMakePerl::Command::Packaging – common routines for 'make' and 'refresh' dh-make-perl commands"
---

<p>DhMakePerl::Command::Packaging – common routines for 'make' and 'refresh' dh-make-perl commands</p> <h2>METHODS</h2>
<dl> 
<dt>main_file(file_name)</dt> 
<dd>Constructs a file name relative to the main source directory, &quot;main_dir&quot;</dd> 
<dt>debian_file(file_name)</dt> 
<dd>Constructs a file name relative to the debian/ sub-directory of the main source directory.</dd> 
<dt>explained_dependency <i>$reason</i><i></i>, <i></i><i>$dependencies</i><i></i>, <i></i><i>@dependencies</i><i></i></dt> 
<dd>Adds the list of dependencies to <i>$dependencies</i><i></i> and shows <i></i><i>$reason</i><i></i> if in verbose mode. <p>Used to both bump a dependency and tell the user why.</p> <p><i>$dependencies</i><i></i> is an instance of Debian::Dependencies class, and <i></i><i>@dependencies</i><i></i> is a list of Debian::Dependency instances or strings.</p> <p>The message printed looks like &quot;$reason needs @dependencies&quot;.</p> </dd> 
<dt>configure_cpan</dt> 
<dd>Configure CPAN module. It is safe to call this method more than once, it will do nothing if CPAN is already configured.</dd> 
<dt>discover_dependencies</dt> 
<dd>Just a wrapper around $self-&gt;control-&gt;discover_dependencies which provides the right parameters to it. <p>Returns a list of missing modules.</p> </dd> 
<dt>discover_utility_deps</dt> 
<dd>Determines whether certain versions of <b>debhelper</b>(1) and other packages are needed by the build process. <p>The following special cases are detected:</p> </dd>
</dl> <dl> 
<dt>Module::Build::Tiny</dt> 
<dd>if Module::Build::Tiny is present in the build-dependencies, debhelper dependency is raised to 9.20140227~ in case it was lower before.</dd> 
<dt>dh --with=perl_dbi</dt> 
<dd>A build dependency on &quot;libdbi-perl&quot; is added.</dd> 
<dt>dh --with=perl_openssl</dt> 
<dd>A build dependency on &quot;perl-openssl-defaults&quot; is added.</dd>
</dl> 
<dl> 
<dt>makefile_pl_is_MBC</dt> 
<dd>Checks if <i>Makefile.PL</i> is a compatibility wrapper around Build.PL provided by Module::Build::Compat.</dd> 
<dt>backup_file(file_name)</dt> 
<dd>Creates a backup copy of the specified file by adding &quot;.bak&quot; to its name. If the backup already exists, it is overwritten. <p>Does nothing unless the &quot;backups&quot; option is set.</p> </dd> 
<dt>unquote(<i>string</i>)</dt> 
<dd>Runs its argument through Text::Balanced's &quot;extract_quotelike&quot; method and returns the extracted content with quotes removed. Dies if &quot;extract_quotelike&quot; can't find quoted string.</dd> 
<dt>create_upstream_metadata</dt> 
<dd>Populates <i>debian/upstream/metadata</i> with information from <i>META</i>, using Debian::Upstream::Metadata::Perl.</dd> 
<dt>cme_fix_dpkg_control</dt> 
<dd>The equivalent of letting <b>cme</b>(1) reformat and fix <i>debian/control</i>.</dd>
</dl> <h2>COPYRIGHT &amp; LICENSE</h2>
<dl> 
<dt>Copyright (C) 2000, 2001 Paolo Molaro &lt;lupus@debian.org&gt;</dt> 
 
<dt>Copyright (C) 2002, 2003, 2008 Ivan Kohler &lt;ivan-debian@420.am&gt;</dt> 
 
<dt>Copyright (C) 2003, 2004 Marc 'HE' Brockschmidt &lt;he@debian.org&gt;</dt> 
 
<dt>Copyright (C) 2005-2007 Gunnar Wolf &lt;gwolf@debian.org&gt;</dt> 
 
<dt>Copyright (C) 2006 Frank Lichtenheld &lt;djpig@debian.org&gt;</dt> 
 
<dt>Copyright (C) 2007-2026, gregor herrmann &lt;gregoa@debian.org&gt;</dt> 
 
<dt>Copyright (C) 2007-2013 Damyan Ivanov &lt;dmn@debian.org&gt;</dt> 
 
<dt>Copyright (C) 2008, Roberto C. Sanchez &lt;roberto@connexer.com&gt;</dt> 
 
<dt>Copyright (C) 2009-2011, Salvatore Bonaccorso &lt;carnil@debian.org&gt;</dt> 
 
<dt>Copyright (C) 2011, Nicholas Bamber &lt;nicholas@periapt.co.uk&gt;</dt> 
 
<dt>Copyright (c) 2016, Nick Morrott &lt;knowledgejunkie@gmail.com&gt;</dt> 
 
<dt>Copyright (c) 2017, David Miguel Susano Pinto &lt;carandraug+dev@gmail.com&gt;</dt> 

</dl>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License version 2 as published by the Free Software Foundation.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA.</p>
