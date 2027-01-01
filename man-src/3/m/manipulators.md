---
title: "manipulators(3)"
name: "manipulators"
section: "3"
letter: "m"
url: "/docs/linux/man/3-manipulators/"
description: "FBB::Manipulators – Manipulators defined in the FBB namespace"
---

<p>FBB::Manipulators – Manipulators defined in the FBB namespace</p> <h2>DESCRIPTION</h2>
<p>Various manipulators are defined within the <b>FBB</b> namespace. This manual page provides an overview of the manipulators that are currently defined in the <b>FBB</b> namespace.</p> <h2>MANIPULATORS</h2>
<dl> 
<dt>o</dt> 
<dd><b>FBB::center</b>: <br/> defined in <i>bobcat/align</i> This manipulator can be specified when constructing an <b>FBB::Align</b> object to indicate that a table column should center its content.</dd> 
<dt>o</dt> 
<dd><b>FBB::decindent</b>: <br/> defined in <i>bobcat/indent</i> This manipulator reduces the indentation level.</dd> 
<dt>o</dt> 
<dd><b>FBB::def</b>: <br/> defined in <i>bobcat/table</i> This manipulator `completes’ a <b>Table</b> object to a full rectangular object. It can be inserted into a <b>Table</b> object.</dd> 
<dt>o</dt> 
<dd><b>FBB::eoi</b>: <br/> defined in <i>bobcat/eoi</i> Inserting this manipulator indicates `end of input’ of streams initialized with classes derived from <i>std::streambuf</i> receiving information from external sources. Examples (non-exhaustive list) are found in the classes <b>EncryptBuf, HMacBuf, OfdBuf, Process</b>. Usually classes supporting the <i>eoi</i> manipulator also offer a member <i>eoi</i> performing the same actions as the manipulator.</dd> 
<dt>o</dt> 
<dd><b>FBB::err</b>: <br/> defined in <i>bobcat/msg</i> Generates an error message.</dd> 
<dt>o</dt> 
<dd><b>FBB::errnodescr</b>: <br/> defined in <i>bobcat/exception</i> Inserts the textual description of the current <i>::errno</i> value into the <i>ostream</i> into which the manipulator is inserted. If <i>errno == 0</i> nothing is inserted.</dd> 
<dt>o</dt> 
<dd><b>FBB::fatal</b>: <br/> defined in <i>bobcat/msg</i> Generates a fatal message, followed by an <b>Exception</b><b>(1)</b> exception.</dd> 
<dt>o</dt> 
<dd><b>FBB::fs</b>: <br/> defined in <i>bobcat/tablebuf</i> Starts the definition of the next element in a table.</dd> 
<dt>o</dt> 
<dd><b>FBB::info</b>: <br/> defined in <i>bobcat/msg</i> Generates an informational message.</dd> 
<dt>o</dt> 
<dd><b>FBB::incindent</b>: <br/> defined in <i>bobcat/indent</i> This manipulator will increment the indentation level.</dd> 
<dt>o</dt> 
<dd><b>FBB::indent</b>: <br/> defined in <i>bobcat/indent</i> This manipulator inserts the currently defined number of indentation blanks into an <i>ostream</i>.</dd> 
<dt>o</dt> 
<dd><b>FBB::indentdec</b>: <br/> defined in <i>bobcat/indent</i> This manipulator will insert, then reduce the indentation level.</dd> 
<dt>o</dt> 
<dd><b>FBB::indentinc</b>: <br/> defined in <i>bobcat/indent</i> This manipulator will insert, then increment the indentation level.</dd> 
<dt>o</dt> 
<dd><b>FBB::lm</b>: <br/> defined in <i>bobcat/ofoldbuf</i> This manipulator sets the left margin of <b>FBB::OFoldStream</b> objects.</dd> 
<dt>o</dt> 
<dd><b>FBB::mlm</b>: <br/> defined in <i>bobcat/ofoldbuf</i> This manipulator modifies (alters) the left margin of <b>FBB::OFoldStream</b> objects.</dd> 
<dt>o</dt> 
<dd><b>FBB::nlindent</b>: <br/> defined in <i>bobcat/indent</i> This manipulator will insert a newline, then indent.</dd> 
<dt>o</dt> 
<dd><b>FBB::rs</b>: <br/> defined in <i>bobcat/tablebuf</i> Starts the definition of the next row in a table.</dd> 
<dt>o</dt> 
<dd><b>FBB::spool</b>: <br/> defined in <i>bobcat/msg</i> Generates a (partial) informational message.</dd> 
<dt>o</dt> 
<dd><b>FBB::warning</b>: <br/> defined in <i>bobcat/msg</i> Generates a warning message.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>bobcat</b>(7), <b>columnwidth</b>(3bobcat), <b><a href="/docs/linux/man/3-eoi/">eoi</a></b>(3bobcat), <b>equalwidth</b>(3bobcat), <b>indent</b>(3bobcat), <b>lm</b>(3bobcat), <b>mlm</b>(3bobcat), <b>msg</b>(3bobcat), <b>table</b>(3bobcat)</p> <h2>BUGS</h2>
<p>None Reported.</p> <h2>BOBCAT PROJECT FILES</h2>
<dl> 
<dt>o</dt> 
<dd><i>https://fbb-git.gitlab.io/bobcat/</i>: gitlab project page;  </dd>
</dl>
<p>Debian Bobcat project files:</p>
<dl> 
<dt>o</dt> 
<dd><i>libbobcat6</i>: debian package containing the shared library, changelog and copyright note;</dd> 
<dt>o</dt> 
<dd><i>libbobcat-dev</i>: debian package containing the static library, headers, manual pages, and developer info;  </dd>
</dl> <h2>BOBCAT</h2>
<p>Bobcat is an acronym of `Brokken’s Own Base Classes And Templates’.</p> <h2>COPYRIGHT</h2>
<p>This is free software, distributed under the terms of the GNU General Public License (GPL).</p> <h2>AUTHOR</h2>
<p>Frank B. Brokken (<b>f.b.brokken@rug.nl</b>).</p>
