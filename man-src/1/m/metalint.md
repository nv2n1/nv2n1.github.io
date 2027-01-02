---
title: "metalint(1)"
name: "metalint"
section: "1"
letter: "m"
url: "/docs/linux/man/1-metalint/"
description: "metalint – a metaconfig unit consistency checker"
---

<p>metalint – a metaconfig unit consistency checker</p> <h2>SYNOPSIS</h2>
<pre><code>metalint [ -hklsV ] [ -L dir ]</code></pre><h2>DESCRIPTION</h2>
<p><i>Metalint</i> parses the units and performs some extensive consistency checks, to make sure the whole set is sound. Due to the relatively huge amount of units available, it is becoming very difficult to maintain the units manually, and an automated process can be of real help, although not perfect.</p>
<p><i>Metalint</i> operates from within your top level package directory and is used to make sure your own private units are correctly relying on the publicly available units. If you intensively develop new units, you should run <i>metalint</i> on them before making them publicly available.</p> <h2>OPTIONS</h2>
<p><i>Metalint</i> recognizes the following set of options:</p>
<dl> 
<dt><b>-h</b></dt> 
<dd>Print a short usage description and exit.</dd> 
<dt><b>-k</b></dt> 
<dd>Keep temporary <i>.MT</i> directory.</dd> 
<dt><b>-l</b></dt> 
<dd>(not implemented yet) By default, <i>metalint</i> only reports problems related to your own private units. This switch directs <i>metalint</i> to also report problems in publicly available units.</dd> 
<dt><b>-s</b></dt> 
<dd>Silent mode.</dd> 
<dt><b>-L</b><i> dir</i></dt> 
<dd>Override default library location. Normally only useful for metaconfig maintainers to locally check the units being developed instead of the publicly available ones. The <i>dir</i> specified is the one containing the units <i>U</i> directory.</dd> 
<dt><b>-V</b></dt> 
<dd>Print version number and exit.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<p>The following diagnostics may be emitted by <i>metalint</i>:</p>
<dl> 
<dt>&quot;(?MAKE) command line must start with a leading TAB character.&quot;</dt> 
<dd>Self explanatory.</dd> 
<dt>&quot;(?MAKE) fourth pick argument is missing.&quot;</dt> 
<dd>Self explanatory.</dd> 
<dt>&quot;(?MAKE) fourth pick argument should probably be the %&lt; macro.&quot;</dt> 
<dd>When the fourth argument is not a relative path, it is expected to be the current unit name, which is best described using the &quot;%&lt;&quot; string, a macro handled by <i>metaconfig</i> and which is substituted with the current unit name.</dd> 
<dt>&quot;(?MAKE) ignoring duplicate dependency listing line.&quot;</dt> 
<dd>More than one ?MAKE: line bearing dependencies was found in the unit. There may be only one such line, although multiple ?MAKE action lines may occur.</dd> 
<dt>&quot;(?MAKE) special unit 'Xxx' should not be listed as made.&quot;</dt> 
<dd>A special unit symbol (first letter capitalized) may only be listed as made in the special unit itself. To suppress this warning in legitimate cases, add a '+' in front of the offending symbol (note that for non-special units, the '+' in this position indicates an internal symbol which should not appear in the config.sh file).</dd> 
<dt>&quot;(?MAKE) '+xxx' is listed x times.&quot;</dt> 
<dd>A conditional dependency is listed more than once. This is harmless though.</dd> 
<dt>&quot;(?MAKE) 'xxx' is listed x times.&quot;</dt> 
<dd>A normal depdendency is listed more than once. Again, an harmless error.</dd> 
<dt>&quot;(?MAKE) 'xxx' listed as both conditional and full dependency.&quot;</dt> 
<dd>Symbol is listed as a normal dependency and as a conditional one. <i>Metaconfig</i> will consider this as being a full dependency, but that may not be what you initially wanted...</dd> 
<dt>&quot;(?MAKE) pick needs a command argument.&quot;</dt> 
<dd>There is no command name after the special &quot;pick&quot; directive, which is invalid.</dd> 
<dt>&quot;(?MAKE) third pick argument must be $@.</dt> 
<dd>The third argument to the special &quot;pick&quot; directive must be $@, litterally.</dd> 
<dt>&quot;(?MAKE) unknown pick command 'xxx'.</dt> 
<dd>The command argument listed for the special &quot;pick&quot; directive is unknown.</dd> 
<dt>&quot;(?MAKE) weird fourth argument 'xxx' to pick.</dt> 
<dd>The fourth argument for pick, the target file, should be a unit name, a file path introduced by &quot;./&quot; or the special &quot;%&lt;&quot; token.</dd> 
<dt>&quot;(?Y) unknown layout directive 'xxx'.&quot;</dt> 
<dd>Layout directives may only be one of <i>top</i>, <i>default</i> or <i>bottom</i>, but case does not matter. An unknown directive is just ignored and handled as if <i>default</i> had been specified.</dd> 
<dt>&quot;(?S) duplicate description for variable '$xxx'.&quot;</dt> 
<dd>Shell symbol is described more than once, and that will produce two entries in the Glossary.</dd> 
<dt>&quot;(?S) variable '$xxx' is not listed on ?MAKE: line.&quot;</dt> 
<dd>The unit describes a shell symbol entry which cannot be used externally since not listed as a dependency.</dd> 
<dt>&quot;(?S) syntax error in ?S: construct.&quot;</dt> 
<dd>Self explanatory.</dd> 
<dt>&quot;(?C) duplicate description for symbol 'XXX'.&quot;</dt> 
<dd>C symbol is described more than once, and that will produce two entries for it in the Glossary.</dd> 
<dt>&quot;(?C) syntax error in ?C: construct.&quot;</dt> 
<dd>Self explanatory.</dd> 
<dt>&quot;(?H) symbol 'XXX' was already defined.&quot;</dt> 
<dd>Apparently, two ?H: lines are defining the same C symbol.</dd> 
<dt>&quot;(?H) variable '$xxx' not even listed on ?MAKE: line.&quot;</dt> 
<dd>A variable is used, but not listed on the dependency line.</dd> 
<dt>&quot;(?H) section was already terminated by '?H:.'.&quot;</dt> 
<dd>There can be no more ?H: lines after the first '?H:.' marking the end of that section.</dd> 
<dt>&quot;(?H) uncommon cpp line should be protected with '?%&lt;:'.&quot;</dt> 
<dd>All ?H: lines that are recognized by <i>metaconfig</i> and thus <i>metalint</i> have their inclusion in config.h automatically protected by a suitable symbol if none is provided. However, unrecognized lines must be protected with the '?%&lt;:' sequence to avoid their inclusion should the unit not be loaded in Configure.</dd> 
<dt>&quot;(?H) line should not be listed here but in '?C:'.&quot;</dt> 
<dd>Only cpp lines should appear in the ?H: section. If you have a comment to put regarding the symbol, use ?C:. If you want to comment a particular generation sequence, put them into ?X: comment so that they don't make it into config.h.</dd> 
<dt>&quot;(?H) constraint 'xxx' is an unknown symbol.&quot;</dt> 
<dd>All the leading ?sym: constraints on the ?H: lines should be a valid shell or C symbol, defined in the unit.</dd> 
<dt>&quot;(?M) syntax error in ?M: construct.&quot;</dt> 
<dd>Self explanatory.</dd> 
<dt>&quot;(?M) symbol 'xxx' already listed on a ?M: line in 'yyy'.&quot;</dt> 
<dd>A magic definition for symbol xxx is attempted, but another one was already provided in unit yyy.</dd> 
<dt>&quot;(?V) visible declaration in non-special unit ignored.&quot;</dt> 
<dd>Visible declarations (?V: lines) may only appear in special units. Otherwise, they are meaningless.</dd> 
<dt>&quot;(?V) wanted variable '$xxx' made visible.&quot;</dt> 
<dd>A wanted variable (described as a dependency on the ?MAKE: line) cannot be made visible since that does not make any sense: the unit cannot depend on it and then advertise it as being locally defined.</dd> 
<dt>&quot;(?V) defined variable '$xxx' made visible.&quot;</dt> 
<dd>A defined variable (listed as made on the ?MAKE: line) cannot be made visible, since it could as well be directly wanted in another unit.</dd> 
<dt>&quot;(?V) variable '$xxx' already made visible by unit yyy.&quot;</dt> 
<dd>Inconsistent declaration: two units are making one single symbol visible...</dd> 
<dt>&quot;(?V) variable '$xxx' already read-write visible in yyy.&quot;</dt> 
<dd>The variable was already made visible as read-write by another unit.</dd> 
<dt>&quot;(?V) variable '$xxx' already read-only visible in yyy.&quot;</dt> 
<dd>The variable was already made visible as read-only by another unit.</dd> 
<dt>&quot;(?W) variable '$xxx' already wanted.&quot;</dt> 
<dd>Variable is already wanted, there is no need to explicitly ask for it here.</dd> 
<dt>&quot;(?W) variable '$xxx' also locally defined.&quot;</dt> 
<dd>A wanted variable would conflict with a locally defined variable and could result in getting a garbage value.</dd> 
<dt>&quot;(?W) variable '$xxx' already listed on a ?W: line in 'yyy'.&quot;</dt> 
<dd>The variable in the shell symbol section of a ?W: line can only appear in one unit.</dd> 
<dt>&quot;(?F) produced file 'xxx' mutiply declared.&quot;</dt> 
<dd>The file is listed more than once on the ?F: line, under the same name. This does not appear when declaring both a private UU file and a public file with the same name, for instance.</dd> 
<dt>&quot;(?F) UU file 'xxx' in non-special unit ignored.&quot;</dt> 
<dd>Private UU files (i.e. files like the <i>myread</i> script created for later perusal by <i>Configure</i>) may only be created in special units. Exceptions allowed if the ?F: line is preceded by a proper ?LINT: hint.</dd> 
<dt>&quot;(?F) file 'xxx' already exported by yyy.U.&quot;</dt> 
<dd>The listed file 'xxx' is already reported exported (listed likewise) in the other unit yyy.U and is conflicting. An exported file is a generated file above the UU directory.</dd> 
<dt>&quot;(?F) UU file 'xxx' already created by yyy.U.&quot;</dt> 
<dd>The listed file 'xxx' is already created in the UU directory by the other unit yyy.U. A created file is listed as ./xxx on the ?F: line.</dd> 
<dt>&quot;(?T) temporary symbol '$xxx' multiply declared.&quot;</dt> 
<dd>Self explanatory.</dd> 
<dt>&quot;directive should come after ?MAKE declarations.&quot;</dt> 
<dd>The directive listed between () at the beginning of this message should really come after the ?MAKE: lines. You must reorder the unit or <i>metalint</i> will not be able to properly diagnose problems.</dd> 
<dt>&quot;control sequence '?XXX:' ignored within body.&quot;</dt> 
<dd>Attempt to use a control line other than ?X: or ?LINT: in the unit body, which should be only shell code</dd> 
<dt>&quot;variable '$xxx' is changed.&quot;</dt> 
<dd>A variable listed as wanted in the dependency line is changed. Such a variable should be read-only for the unit. Use the <i>change</i> lint hint to suppress this message in pathological cases.</dd> 
<dt>&quot;no ?MAKE: line describing dependencies.&quot;</dt> 
<dd>Every unit should have a dependency line, or it will be silently ignored by <i>metaconfig</i>. This message is suppressed by a ?LINT: empty hint.</dd> 
<dt>&quot;first body line should be a general ': description'.&quot;</dt> 
<dd>The very first shell line of the unit that will be added to the generated Configure script should hold a description of the unit's purpose, on a ':' line. There must be a space after the ':', since it is interpreted by the shell, and the description should avoid meta-characters like '(' or '&gt;' unless the whole string is quoted. This message is suppressed by a ?LINT: nocomment hint.</dd> 
<dt>&quot;missing space after ':' to make it a comment.&quot;</dt> 
<dd>A line starting by ':' is interpreted by the shell but will be ignored. There must be a space after the ':' though, or the shell will try to execute an unknown command...</dd> 
<dt>&quot;found unquoted meta-character &gt; on comment line.&quot;</dt> 
<dd>A line starting by ':' is interpreted by the shell but will be ignored. This means that meaningful meta-characters such as '(' or '&gt;' must be quoted or escaped with a leading backslash.</dd> 
<dt>&quot;found dangling quote on ':' comment line.&quot;</dt> 
<dd>An unclosed single or double quote was spotted on a ':' comment line. Since those lines are interpreted by the shell, albeit ignored, all quotes must match perfectly.</dd> 
<dt>&quot;not ending with a blank line.&quot;</dt> 
<dd>Since all units are gathered together to form one big script, it is recommended (hence enforced by <i>metalint</i>) that every unit file end with an empty line.</dd> 
<dt>&quot;last line not ending with a new-line character.&quot;</dt> 
<dd>This is merely intended to users whose editor does not always append a new-line at the end of text files. Should not happen when you use <i>vi</i>.</dd> 
<dt>&quot;symbol '$xxx' was not described.&quot;</dt> 
<dd>The shell symbol defined by this unit was not documented. Use the <i>describe</i> lint hint to suppress this message.</dd> 
<dt>&quot;C symbol 'XXX' was not described.&quot;</dt> 
<dd>The C symbol defined by this unit was not documented. Use the <i>known</i> lint hint to suppress this message.</dd> 
<dt>&quot;C symbol 'XXX' was not defined by any ?H: line.&quot;</dt> 
<dd>A C symbol was advertised by never defined, hence it cannot appear in the <i>config.h</i> file and is therefore useless...</dd> 
<dt>&quot;variable '$xxx' should have been set.&quot;</dt> 
<dd>A variable listed on the make line as made by the unit was not set by the shell code body. Use the <i>set</i> lint hint to suppress this message in pathological cases.</dd> 
<dt>&quot;unused dependency variable '$xxx'.&quot;</dt> 
<dd>Apparently no usage is made from a shell variable. Use the <i>change</i> or <i>use</i> lint hints (depending on the situation) to suppress this message.</dd> 
<dt>&quot;unused conditional variable '$xxx'.</dt> 
<dd>Apparently no usage is made from this conditional dependency. The <i>change</i> or <i>use</i> lint hints can be used to suppress this message.</dd> 
<dt>&quot;unused temporary variable '$xxx'.&quot;</dt> 
<dd>A variable declared as temporary in a ?T: line is not used. The <i>use</i> lint hint will fool <i>metalint</i> into thinking it's indeed used.</dd> 
<dt>&quot;unknown control sequence '?XXX:'.&quot;</dt> 
<dd>Attempt to use an unknown control sequence.</dd> 
<dt>&quot;unknown LINT request 'false' ignored.&quot;</dt> 
<dd>An unknown ?LINT: tag was used. All such tags must be spelled out in lowercase.</dd> 
<dt>&quot;symbol '$xxx' has no default value.&quot;</dt> 
<dd>A symbol used as a conditional dependency in some unit has no default value set by a ?D: line.</dd> 
<dt>&quot;stale ?MAKE: dependency 'xxx'.&quot;</dt> 
<dd>Unit lists a symbol as a dependency, but that symbol is otherwise unknown, i.e. never appears as made by any other unit.</dd> 
<dt>&quot;symbol '$xxx' missing from ?MAKE.&quot;</dt> 
<dd>A symbol used or defined was not listed as a dependency in the ?MAKE: line.</dd> 
<dt>&quot;missing xxx from ?MAKE for visible '$yyy'.&quot;</dt> 
<dd>A symbol defined as visible by a special unit is used, but that special unit is not part of the dependency line.</dd> 
<dt>&quot;stale ?M: dependency 'xxx'.&quot;</dt> 
<dd>Magic line lists a C symbol as a dependency but that symbol is not known by any unit.</dd> 
<dt>&quot;unknown symbol '$xxx'.&quot;</dt> 
<dd>I have no idea about what this symbol is. If the variable is externally define, this warning can be suppresed via a proper ?LINT: extern.</dd> 
<dt>&quot;read-only symbol '$xxx' is set.&quot;</dt> 
<dd>A symbol that should be read-only is set by the unit's shell code body.</dd> 
<dt>&quot;obsolete symbol 'xxx' is used.&quot;</dt> 
<dd>An obsolete symbol is used in the unit's shell code.</dd> 
<dt>&quot;undeclared symbol '$xxx' is set.&quot;</dt> 
<dd>The unit tries to set a shell variable which has not been otherwise declared as made or as a temporary variable, or whatever.</dd> 
<dt>&quot;unclosed ?H: section.&quot;</dt> 
<dd>The ?H: section was not terminated by a single '?H:.' line before the body of the unit or the start of another ?C: section.</dd> 
<dt>&quot;C symbol 'xxx' is defined in the following units:&quot;</dt> 
<dd>The C symbol is defined in more that one unit. Offending units are listed.</dd> 
<dt>&quot;Shell symbol 'xxx' is defined in the following units:&quot;</dt> 
<dd>A shell symbol is defined in more than one unit. Offending units folllow.</dd> 
<dt>&quot;Shell symbol 'xxx' is altogether:&quot;</dt> 
<dd>A shell symbol is defined by some units, obsoleted by others and used as a temporary.</dd> 
<dt>&quot;Shell symbol 'xxx' is both defined and obsoleted:&quot;</dt> 
<dd>Self explanatory.</dd> 
<dt>&quot;Shell symbol 'xxx' is both defined and used as temporary:&quot;</dt> 
<dd>Self explanatory.</dd> 
<dt>&quot;Shell symbol 'xxx' obsoleted also used as temporary:&quot;</dt> 
<dd>Self explanatory.</dd> 
<dt>&quot;definition of '$xxx' not closed by '?S:.'.&quot;</dt> 
<dd>Self explanatory.</dd> 
<dt>&quot;definition of 'XXX' not closed by '?C:.'.&quot;</dt> 
<dd>Self explanatory.</dd> 
<dt>&quot;magic definition of 'xxx' not closed by '?M:.'.&quot;</dt> 
<dd>Self explanatory.</dd> 
<dt>&quot;variable '$xxx' is defined externally.&quot;</dt> 
<dd>A variable defined externally (i.e. in another unit) is used, without proper dependency information. Use the <i>extern</i> lint hint to suppress this message.</dd> 
<dt>&quot;file 'xxx' was not created.&quot;</dt> 
<dd>A file listed as a private UU file is not created by the special unit. Creation is detected by seing an explicit shell redirection to the file, not by an implicit creation (such as a C compilation would for instance). All special units should create only shell scripts explicitly anyway so this message cannot be suppressed via a lint hint.</dd> 
<dt>&quot;local file 'xxx' may override the one set by 'unit.U'.&quot;</dt> 
<dd>You are attempting to create a local file, but the special unit creates one bearing the exact same name and should it be loaded before within <i>Configure</i>, you would override that file. Change the name of your local file.</dd> 
<dt>&quot;unused temporary file 'xxx'.</dt> 
<dd>The file was declared on the ?F: line but does not appear to be used anywhere.</dd> 
<dt>&quot;mis-used temporary file 'xxx'.</dt> 
<dd>A local temporary file has been declared on the ?F: line and is used in a way that may not be the proper one. Indeed, all such local files should be called with an explicit relative path, to avoid PATH lookups which could get you another file.</dd> 
<dt>&quot;you might not always get file 'xxx' from 'unit.U'.&quot;</dt> 
<dd>You seem to be calling the specified file, but not by using an explicit relative pathname. Relying on the PATH to find this file is not safe. To fix this problem, call your file using somthing like <i>./xxx</i>.</dd> 
<dt>&quot;missing Unit from ?MAKE for private file 'xxx'.&quot;</dt> 
<dd>You are using a private UU file without listing the special unit that produces it in your dependency line. Add the unit to your dependency list.</dd> 
<dt>&quot;unknown private file 'xxx'.&quot;</dt> 
<dd>The file does not appear on any ?F: line; however it should.</dd> 
<dt>&quot;File 'xxx' is defined in the following units:&quot;</dt> 
<dd>The listed units cannot seem to agree on who is defining the file.</dd> 
<dt>&quot;empty here-document name discouraged.&quot;</dt> 
<dd>You should refrain from using empty names for here documents, as <i>metalint</i> will not monitor those.</dd> 
<dt>&quot;unclosed here-document xxx started line x.&quot;</dt> 
<dd>The opened here-document at line x was never closed in this unit. This generally mean that when the unit is used, the generated script will not work!</dd> 
<dt>&quot;spurious 'LINT xxx' directive.&quot;</dt> 
<dd>You have inserted a ?LINT: directive that is not used to shut-up warnings.</dd> 
<dt>&quot;Cycle found for:&quot;</dt> 
<dd>There is a dependency cycle found for the symbols listed. Only the symbols involved in the cycle are listed.</dd> 
<dt>&quot;Cycle involves:&quot;</dt> 
<dd>An exerpt of the dependencies where the cycle was found is listed. This may involve far more symbols than the previous message, because <i>metalint</i> actually rescans the rules to emphasize the cycle and stops whenever it has found one, i.e. it does not try to minimize it (the cycle is found using another algorithm, which unfortunately cannot spit it out but only say for sure there is one).</dd>
</dl> <h2>REFERENCE</h2>
<p><i>Metalint</i> uses the following control lines, which are otherwise ignored by <i>metaconfig</i>:</p>
<dl> 
<dt>?V:<i>read-only symbols</i>:<i>read-write symbols</i></dt> 
<dd>This line should be used only in special units. It lists all the shell variable defined by the unit which should not be used directly as dependencies by other units: they must include this special unit in their dependency list if they make use of any of the symbols described here. Those can be viewed as exported symbols which you inherit from when depending from the unit. Symbols may be exported read-only or read-write.</dd> 
<dt>?F:<i>files created</i></dt> 
<dd>This line serves two purposes: it is a <i>metalint</i> hint, and also a placeholder for future <i>jmake</i> use. It must list three kind of files: the temporary one which are created for a test, the private UU ones created in the UU directory for later perusal, and the public ones left in the root directory of the package. Temporary files must be listed with a preceding '!' character (meaning &quot;no! they're not re-used later!&quot;), private UU files should be preceded by a './' (meaning: to use them, say <i>./file</i>, not just <i>file</i>), and public ones should be named as-is.</dd> 
<dt>?T:<i>shell temporaries</i></dt> 
<dd>This line should list all the shell variables used as temporaries within the unit's body. This line should be kept accurate, and prevents you from writing a unit defining a symbol which would be used as a scratch variable in another unit...</dd> 
<dt>?LINT:<i>keyword</i> <i>symbol_list</i></dt> 
<dd>Specifies a lint hint. The following keywords are available:</dd>
</dl> <dl> 
<dt><i>change</i></dt> 
<dd>shell variable ok to be changed</dd> 
<dt><i>create</i></dt> 
<dd>persistent file ok to be created by non-special unit</dd> 
<dt><i>define</i></dt> 
<dd>shell variables listed are defined in this unit</dd> 
<dt><i>describe</i></dt> 
<dd>listed shell variables are described by ?S:</dd> 
<dt><i>extern</i></dt> 
<dd>variable known to be externally defined</dd> 
<dt><i>empty</i></dt> 
<dd>unit file is empty and kept only as a placeholder.</dd> 
<dt><i>known</i></dt> 
<dd>listed C variables are described</dd> 
<dt><i>nocomment</i></dt> 
<dd>unit file is special and may miss a leading ': description' line.</dd> 
<dt><i>nothere</i></dt> 
<dd>listed names are not here documents (e.g. &quot;1 &lt;&lt; foo&quot; in a C program)</dd> 
<dt><i>set</i></dt> 
<dd>listed variables are set</dd> 
<dt><i>use</i></dt> 
<dd>variables listed are used by this unit</dd> 
<dt><i>unclosed</i></dt> 
<dd>listed names of here-documents are not closed in this unit</dd> 
<dt><i>usefile</i></dt> 
<dd>listed file is used (do not prepend name with '!' for temporary ones)</dd>
</dl>
 <h2>AUTHORS</h2>
<p>Harlan Stenn &lt;harlan@mumps.pfcs.com&gt; wrote the first version, based on Larry Wall's <i>metaconfig</i> from dist 2.0. <br/> Raphael Manfredi &lt;Raphael.Manfredi@pobox.com&gt; rewrote it from scratch for 3.0 with a few enhancements.</p> <h2>FILES</h2>
<dl> 
<dt>LIB/dist/mcon/U/*.U</dt> 
<dd>Public unit files</dd> 
<dt>U/*.U</dt> 
<dd>Private unit files <p> <br/> where LIB is /usr/share/dist.</p> </dd>
</dl> <h2>BUGS</h2>
<p>Maybe.</p> <h2>SEE ALSO</h2>
<p>metaconfig(1), metaxref(1)</p>
