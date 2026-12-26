---
title: "dpkg(3)"
name: "dpkg"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dpkg/"
description: "Dpkg – module with core variables"
---

<p>Dpkg – module with core variables</p> <h2>DESCRIPTION</h2>
<p>The Dpkg module provides a set of variables with information concerning this system installation.</p>
<p>It is also the entry point to the Dpkg module hierarchy.</p> <h2>VARIABLES</h2>
<dl> 
<dt>$Dpkg::PROGNAME</dt> 
<dd>Contains the name of the current program.</dd> 
<dt>$Dpkg::PROGVERSION</dt> 
<dd>Contains the version of the dpkg suite.</dd> 
<dt>$Dpkg::PROGMAKE</dt> 
<dd>Contains the name of the system GNU make program.</dd> 
<dt>$Dpkg::PROGTAR</dt> 
<dd>Contains the name of the system GNU tar program.</dd> 
<dt>$Dpkg::PROGPATCH</dt> 
<dd>Contains the name of the system GNU patch program (or another implementation that is directory traversal resistant).</dd> 
<dt>$Dpkg::CONFDIR</dt> 
<dd>Contains the path to the dpkg system configuration directory.</dd> 
<dt>$Dpkg::ADMINDIR</dt> 
<dd>Contains the path to the dpkg database directory.</dd> 
<dt>$Dpkg::LIBDIR</dt> 
<dd>Contains the path to the dpkg methods and plugins directory.</dd> 
<dt>$Dpkg::DATADIR</dt> 
<dd>Contains the path to the dpkg architecture tables directory.</dd>
</dl> <h2>MODULES</h2>
<p>The following is the list of public modules within the Dpkg hierarchy. Only modules with versions 1.00 or higher, and only the interfaces documented in their POD are considered public.</p>
<dl> 
<dt>Dpkg</dt> 
<dd>This module, core variables.</dd> 
<dt>Dpkg::Arch</dt> 
<dd>Architecture handling functions.</dd> 
<dt>Dpkg::BuildFlags</dt> 
<dd>Set, modify and query compilation build flags.</dd> 
<dt>Dpkg::BuildInfo</dt> 
<dd>Build information functions.</dd> 
<dt>Dpkg::BuildOptions</dt> 
<dd>Parse and manipulate <b>DEB_BUILD_OPTIONS</b>.</dd> 
<dt>Dpkg::BuildProfiles</dt> 
<dd>Parse and manipulate build profiles.</dd> 
<dt>Dpkg::Changelog</dt> 
<dd>Parse changelogs.</dd> 
<dt>Dpkg::Changelog::Entry</dt> 
<dd>Represents a changelog entry.</dd> 
<dt>Dpkg::Changelog::Parse</dt> 
<dd>Generic changelog parser for <i>dpkg-parsechangelog</i>.</dd> 
<dt>Dpkg::Checksums</dt> 
<dd>Generate and parse checksums.</dd> 
<dt>Dpkg::Compression</dt> 
<dd>Simple database of available compression methods.</dd> 
<dt>Dpkg::Compression::FileHandle</dt> 
<dd>Transparently compress and decompress files.</dd> 
<dt>Dpkg::Compression::Process</dt> 
<dd>Wrapper around compression tools.</dd> 
<dt>Dpkg::Conf</dt> 
<dd>Parse <i>dpkg</i> configuration files.</dd> 
<dt>Dpkg::Control</dt> 
<dd>Parse and manipulate Debian control information (<i>.dsc</i>, <i>.changes</i>, <i>Packages</i>/<i>Sources</i> entries, etc.).</dd> 
<dt>Dpkg::Control::Changelog</dt> 
<dd>Represent fields output by <i>dpkg-parsechangelog</i>.</dd> 
<dt>Dpkg::Control::Fields</dt> 
<dd>Manage (list of known) control fields.</dd> 
<dt>Dpkg::Control::Hash</dt> 
<dd>Parse and manipulate a stanza of deb822 fields.</dd> 
<dt>Dpkg::Control::Info</dt> 
<dd>Parse files like <i>debian/control</i>.</dd> 
<dt>Dpkg::Control::Tests</dt> 
<dd>Parse files like <i>debian/tests/control</i>.</dd> 
<dt>Dpkg::Control::Tests::Entry</dt> 
<dd>Represents a <i>debian/tests/control</i> stanza.</dd> 
<dt>Dpkg::Deps</dt> 
<dd>Parse and manipulate dependencies.</dd> 
<dt>Dpkg::Deps::Simple</dt> 
<dd>Represents a single dependency statement.</dd> 
<dt>Dpkg::Deps::Multiple</dt> 
<dd>Base module to represent multiple dependencies.</dd> 
<dt>Dpkg::Deps::Union</dt> 
<dd>List of unrelated dependencies.</dd> 
<dt>Dpkg::Deps::AND</dt> 
<dd>List of AND dependencies.</dd> 
<dt>Dpkg::Deps::OR</dt> 
<dd>List of OR dependencies.</dd> 
<dt>Dpkg::Deps::KnownFacts</dt> 
<dd>List of installed and virtual packages.</dd> 
<dt>Dpkg::Exit</dt> 
<dd>Push, pop and run exit handlers.</dd> 
<dt>Dpkg::Gettext</dt> 
<dd>Wrapper around Locale::gettext.</dd> 
<dt>Dpkg::IPC</dt> 
<dd>Spawn sub-processes and feed/retrieve data.</dd> 
<dt>Dpkg::Index</dt> 
<dd>Collections of Dpkg::Control (<i>Packages</i>/<i>Sources</i> files for example).</dd> 
<dt>Dpkg::Interface::Storable</dt> 
<dd>Base object serializer.</dd> 
<dt>Dpkg::Path</dt> 
<dd>Common path handling functions.</dd> 
<dt>Dpkg::Source::Format</dt> 
<dd>Parse and manipulate debian/source/format files.</dd> 
<dt>Dpkg::Source::Package</dt> 
<dd>Extract Debian source packages.</dd> 
<dt>Dpkg::Substvars</dt> 
<dd>Substitute variables in strings.</dd> 
<dt>Dpkg::Vendor</dt> 
<dd>Identify current distribution vendor.</dd> 
<dt>Dpkg::Version</dt> 
<dd>Parse and manipulate Debian package versions.</dd>
</dl> <h2>CHANGES</h2> <h3>Version 2.00 (dpkg 1.20.0)</h3>
<p>Remove variables: $version, $progname, $admindir, $dpkglibdir and $pkgdatadir.</p> <h3>Version 1.03 (dpkg 1.18.24)</h3>
<p>New variable: $PROGPATCH.</p> <h3>Version 1.02 (dpkg 1.18.11)</h3>
<p>New variable: $PROGTAR, $PROGMAKE.</p> <h3>Version 1.01 (dpkg 1.17.0)</h3>
<p>New variables: $PROGNAME, $PROGVERSION, $CONFDIR, $ADMINDIR, $LIBDIR and $DATADIR.</p>
<p>Deprecated variables: $version, $admindir, $dpkglibdir and $pkgdatadir.</p> <h3>Version 1.00 (dpkg 1.15.6)</h3>
<p>Mark the module as public.</p> <h2>LICENSE</h2>
<p>See the header comment on each module for their particular license.</p>
