---

title: "latexdiff-fast(1)"
name: "latexdiff-fast"
section: "1"
letter: "l"
url: "/docs/linux/man/1-latexdiff-fast/"
description: "latexdiff – determine and markup differences between two latex files"
---

<p>latexdiff – determine and markup differences between two latex files</p> <h2>SYNOPSIS</h2>
<pre><code>latexdiff [ OPTIONS ] old.tex new.tex &gt; diff.tex</code></pre><h2>DESCRIPTION</h2>
<p>Briefly, <i>latexdiff</i> is a utility program to aid in the management of revisions of latex documents. It compares two valid latex files, here called &quot;old.tex&quot; and &quot;new.tex&quot;, finds significant differences between them (i.e., ignoring the number of white spaces and position of line breaks), and adds special commands to highlight the differences. Where visual highlighting is not possible, e.g. for changes in the formatting, the differences are nevertheless marked up in the source. Note that old.tex and new.tex need to be real files (not pipes or similar) as they are opened twice (unless &quot;--encoding&quot; option is used)</p>
<p>The program treats the preamble differently from the main document. Differences between the preambles are found using line-based differencing (similarly to the Unix diff command, but ignoring white spaces). A comment, &quot;&quot;%DIF &gt;&quot;&quot; is appended to each added line, i.e. a line present in &quot;new.tex&quot; but not in &quot;old.tex&quot;. Discarded lines <br/> are deactivated by prepending &quot;&quot;%DIF &lt;&quot;&quot;. Changed blocks are preceded by comment lines giving information about line numbers in the original files. Where there are insignificant differences, the resulting file &quot;diff.tex&quot; will be similar to &quot;new.tex&quot;. At the end of the preamble, the definitions for <i>latexdiff</i> markup commands are inserted. In differencing the main body of the text, <i>latexdiff</i> attempts to satisfy the following guidelines (in order of priority):</p>
<dl> 
<dt>1.</dt> 
<dd>If both &quot;old.tex&quot; and &quot;new.tex&quot; are valid LaTeX, then the resulting &quot;diff.tex&quot; should also be valid LateX. (NB If a few plain TeX commands are used within &quot;old.tex&quot; or &quot;new.tex&quot; then &quot;diff.tex&quot; is not guaranteed to work but usually will).</dd> 
<dt>2.</dt> 
<dd>Significant differences are determined on the level of individual words. All significant differences, including differences between comments should be clearly marked in the resulting source code &quot;diff.tex&quot;.</dd> 
<dt>3.</dt> 
<dd>If a changed passage contains text or text-producing commands, then running &quot;diff.tex&quot; through LateX should produce output where added and discarded passages are highlighted.</dd> 
<dt>4.</dt> 
<dd>Where there are insignificant differences, e.g. in the positioning of line breaks, &quot;diff.tex&quot; should follow the formatting of &quot;new.tex&quot;</dd>
</dl>
<p>For differencing the same algorithm as <i>diff</i> is used but words instead of lines are compared. An attempt is made to recognize blocks which are completely changed such that they can be marked up as a unit. Comments are differenced line by line but the number of spaces within comments is ignored. Commands including all their arguments are generally compared as one unit, i.e., no mark-up is inserted into the arguments of commands. However, for a selected number of commands (for example, &quot;\caption&quot; and all sectioning commands) the last argument is known to be text. This text is split into words and differenced just as ordinary text (use options to show and change the list of text commands, see below). As the algorithm has no detailed knowledge of LaTeX, it assumes all pairs of curly braces immediately following a command (i.e. a sequence of letters beginning with a backslash) are arguments for that command. As a restriction to condition 1 above it is thus necessary to surround all arguments with curly braces, and to not insert extraneous spaces. For example, write</p>

<pre>  \section{\textem{This is an emphasized section title}}
</pre>
<p>and not</p>

<pre>  \section {\textem{This is an emphasized section title}}
</pre>
<p>or</p>

<pre>  \section\textem{This is an emphasized section title}
</pre>
<p>even though all varieties are the same to LaTeX (but see <b>--allow-spaces</b> option which allows the second variety).</p>
<p>For environments whose content does not conform to standard LaTeX or where graphical markup does not make sense all markup commands can be removed by setting the PICTUREENV configuration variable, set by default to &quot;picture&quot; and &quot;DIFnomarkup&quot; environments; see <b>--config</b> option). The latter environment (&quot;DIFnomarkup&quot;) can be used to protect parts of the latex file where the markup results in illegal markup. You have to surround the offending passage in both the old and new file by &quot;\begin{DIFnomarkup}&quot; and &quot;\end{DIFnomarkup}&quot;. You must define the environment in the preambles of both old and new documents. I prefer to define it as a null-environment,</p>
<p>&quot;\newenvironment{DIFnomarkup}{}{}&quot;</p>
<p>but the choice is yours. Any markup within the environment will be removed, and generally everything within the environment will just be taken from the new file.</p>
<p>It is also possible to difference files which do not have a preamble. <br/> In this case, the file is processed in the main document mode, but the definitions of the markup commands are not inserted.</p>
<p>All markup commands inserted by <i>latexdiff</i> begin with &quot;&quot;\DIF&quot;&quot;. Added blocks containing words, commands or comments which are in &quot;new.tex&quot; but not in &quot;old.tex&quot; are marked by &quot;\DIFaddbegin&quot; and &quot;\DIFaddend&quot;. Discarded blocks are marked by &quot;\DIFdelbegin&quot; and &quot;\DIFdelend&quot;. Within added blocks all text is highlighted with &quot;\DIFadd&quot; like this: &quot;\DIFadd{Added text block}&quot; Selected `safe' commands can be contained in these text blocks as well (use options to show and change the list of safe commands, see below). All other commands as well as braces &quot;{&quot; and &quot;}&quot; are never put within the scope of &quot;\DIFadd&quot;. Added comments are marked by prepending &quot;&quot;%DIF &gt; &quot;&quot;.</p>
<p>Within deleted blocks text is highlighted with &quot;\DIFdel&quot;. Deleted comments are marked by prepending &quot;&quot;%DIF &lt; &quot;&quot;. Non-safe command and curly braces within deleted blocks are commented out with &quot;&quot;%DIFDELCMD &lt; &quot;&quot;.</p> <h2>OPTIONS</h2> <h3>Preamble</h3>
<p>The following options determine the visual markup style by adding the appropriate command definitions to the preamble. See the end of this section for a description of available styles.</p>
<dl> 
<dt><b>--type=markupstyle</b> or <b>-t markupstyle</b></dt> 
<dd>Add code to preamble for selected markup style. This option defines &quot;\DIFadd&quot; and &quot;\DIFdel&quot; commands. Available styles: <p>&quot;UNDERLINE CTRADITIONAL TRADITIONAL CFONT FONTSTRIKE INVISIBLE CHANGEBAR CCHANGEBAR CULINECHBAR CFONTCHBAR BOLD PDFCOMMENT&quot;</p> <p>[ Default: &quot;UNDERLINE&quot; ]</p> </dd> 
<dt><b>--subtype=markstyle</b> or <b>-s markstyle</b></dt> 
<dd>Add code to preamble for selected style for bracketing commands (e.g. to mark changes in margin). This option defines &quot;\DIFaddbegin&quot;, &quot;\DIFaddend&quot;, &quot;\DIFdelbegin&quot; and &quot;\DIFdelend&quot; commands. Available styles: &quot;SAFE MARGIN COLOR DVIPSCOL ZLABEL ONLYCHANGEDPAGE (LABEL)*&quot; <p>[ Default: &quot;SAFE&quot; ] * Subtype &quot;LABEL&quot; is deprecated</p> </dd> 
<dt><b>--floattype=markstyle</b> or <b>-f markstyle</b></dt> 
<dd>Add code to preamble for selected style which replace standard marking and markup commands within floats (e.g., marginal remarks cause an error within floats so marginal marking can be disabled thus). This option defines all &quot;\DIF...FL&quot; commands. Available styles: &quot;FLOATSAFE TRADITIONALSAFE IDENTICAL&quot; <p>[ Default: &quot;FLOATSAFE&quot; ]</p> </dd> 
<dt><b>--encoding=enc</b> or <b>-e enc</b></dt> 
<dd>Specify encoding of old.tex and new.tex. Typical encodings are &quot;ascii&quot;, &quot;utf8&quot;, &quot;latin1&quot;, &quot;latin9&quot;. A list of available encodings can be obtained by executing <p>&quot;perl -MEncode -e 'print join (&quot;\n&quot;,Encode-&quot;encodings( &quot;:all&quot; )) ;' &gt;</p> <p>If this option is used, then old.tex, new.tex are only opened once. [Default encoding is utf8 unless the first few lines of the preamble contain an invocation &quot;\usepackage[..]{inputenc}&quot; in which case the encoding chosen by this command is asssumed. Note that ASCII (standard latex) is a subset of utf8]</p> </dd> 
<dt><b>--preamble=file</b> or <b>-p file</b></dt> 
<dd>Insert file at end of preamble instead of generating preamble. The preamble must define the following commands &quot;\DIFaddbegin, \DIFaddend, \DIFadd{..}, \DIFdelbegin,\DIFdelend,\DIFdel{..},&quot; and varieties for use within floats &quot;\DIFaddbeginFL, \DIFaddendFL, \DIFaddFL{..}, \DIFdelbeginFL, \DIFdelendFL, \DIFdelFL{..}&quot; (If this option is set <b>-t</b>, <b>-s</b>, and <b>-f</b> options are ignored.)</dd> 
<dt><b>--packages=pkg1,pkg2,..</b></dt> 
<dd>Tell latexdiff that .tex file is processed with the packages in list loaded. This is normally not necessary if the .tex file includes the preamble, as the preamble is automatically scanned for &quot;\usepackage&quot; commands. Use of the <b>--packages</b> option disables automatic scanning, so if for any reason package specific parsing needs to be switched off, use <b>--packages=none</b>. The following packages trigger special behaviour:</dd>
</dl> <dl> 
<dt>&quot;amsmath&quot;</dt> 
<dd>Configuration variable MATHARRREPL is set to &quot;align*&quot; (Default: &quot;eqnarray*&quot;). (Note that many of the amsmath array environments are already recognised by default as such)</dd> 
<dt>&quot;endfloat&quot;</dt> 
<dd>Ensure that &quot;\begin{figure}&quot; and &quot;\end{figure}&quot; always appear by themselves on a line.</dd> 
<dt>&quot;hyperref&quot;</dt> 
<dd>Change name of &quot;\DIFadd&quot; and &quot;\DIFdel&quot; commands to &quot;\DIFaddtex&quot; and &quot;\DIFdeltex&quot; and define new &quot;\DIFadd&quot; and &quot;\DIFdel&quot; commands, which provide a wrapper for these commands, using them for the text but not for the link defining command (where any markup would cause errors).</dd> 
<dt>&quot;apacite&quot;, &quot;biblatex&quot;</dt> 
<dd>Redefine the commands recognised as citation commands.</dd> 
<dt>&quot;siunitx&quot;</dt> 
<dd>Treat &quot;\SI&quot; as equivalent to citation commands (i.e. protect with &quot;\mbox&quot; if markup style uses ulem package.</dd> 
<dt>&quot;cleveref&quot;</dt> 
<dd>Treat &quot;\cref,\Cref&quot;, etc as equivalent to citation commands (i.e. protect with &quot;\mbox&quot; if markup style uses ulem package.</dd> 
<dt>&quot;glossaries&quot;</dt> 
<dd>Define most of the glossaries commands as safe, protecting them with \mbox'es where needed</dd> 
<dt>&quot;mhchem&quot;</dt> 
<dd>Treat &quot;\ce&quot; as a safe command, i.e. it will be highlighted (note that &quot;\cee&quot; will not be highlighted in equations as this leads to processing errors)</dd> 
<dt>&quot;chemformula&quot; or &quot;chemmacros&quot;</dt> 
<dd>Treat &quot;\ch&quot; as a safe command outside equations, i.e. it will be highlighted (note that &quot;\ch&quot; will not be highlighted in equations as this leads to processing errors)</dd>
</dl> <p>[ Default: scan the preamble for &quot;\usepackage&quot; commands to determine <br/> loaded packages. ]</p> <dl> 
<dt><b>--show-preamble</b></dt> 
<dd>Print generated or included preamble commands to stdout.</dd>
</dl> <h3>Configuration</h3>
<dl> 
<dt><b>--exclude-safecmd=exclude-file</b> or <b>-A exclude-file</b> or <b>--exclude-safecmd=&quot;cmd1,cmd2,...&quot;</b></dt> 
 
<dt><b>--replace-safecmd=replace-file</b></dt> 
 
<dt><b>--append-safecmd=append-file</b> or <b>-a append-file</b> or <b>--append-safecmd=&quot;cmd1,cmd2,...&quot;</b></dt> 
<dd>Exclude from, replace or append to the list of regular expressions (RegEx) matching commands which are safe to use within the scope of a &quot;\DIFadd&quot; or &quot;\DIFdel&quot; command. The file must contain one Perl-RegEx per line (Comment lines beginning with # or % are ignored). Note that the RegEx needs to match the whole of the token, i.e., /^regex$/ is implied and that the initial &quot;\&quot; of the command is not included. The <b>--exclude-safecmd</b> and <b>--append-safecmd</b> options can be combined with the -<b>--replace-safecmd</b> option and can be used repeatedly to add cumulatively to the lists. <br/> <b>--exclude-safecmd</b> and <b>--append-safecmd</b> can also take a comma separated list as input. If a comma for one of the regex is required, escape it thus &quot;\,&quot;. In most cases it will be necessary to protect the comma-separated list from the shell by putting it in quotation marks.</dd> 
<dt><b>--exclude-textcmd=exclude-file</b> or <b>-X exclude-file</b> or <b>--exclude-textcmd=&quot;cmd1,cmd2,...&quot;</b></dt> 
 
<dt><b>--replace-textcmd=replace-file</b></dt> 
 
<dt><b>--append-textcmd=append-file</b> or <b>-x append-file</b> or <b>--append-textcmd=&quot;cmd1,cmd2,...&quot;</b></dt> 
<dd>Exclude from, replace or append to the list of regular expressions matching commands whose last argument is text. See entry for <b>--exclude-safecmd</b> directly above for further details.</dd> 
<dt><b>--replace-context1cmd=replace-file</b></dt> 
 
<dt><b>--append-context1cmd=append-file</b> or</dt> 
 
<dt><b>--append-context1cmd=&quot;cmd1,cmd2,...&quot;</b></dt> 
<dd>Replace or append to the list of regex matching commands whose last argument is text but which require a particular context to work, e.g. &quot;\caption&quot; will only work within a figure or table. These commands behave like text commands, except when they occur in a deleted section, when they are disabled, but their argument is shown as deleted text.</dd> 
<dt><b>--replace-context2cmd=replace-file</b></dt> 
 
<dt><b>--append-context2cmd=append-file</b> or</dt> 
 
<dt><b>--append-context2cmd=&quot;cmd1,cmd2,...&quot;</b></dt> 
<dd>As corresponding commands for context1. The only difference is that context2 commands are completely disabled in deleted sections, including their arguments. <p>context2 commands are also the only commands in the preamble, whose argument will be processed in word-by-word mode (which only works, if they occur no more than once in the preamble). The algorithm currently cannot cope with repeated context2 commands in the preamble, as they occur e.g. for the &quot;\author&quot; argument in some journal styles (not in the standard styles, though If such a repetition is detected, the whole preamble will be processed in line-by-line mode. In such a case, use &quot;--replace-context2cmd&quot; option to just select the commands, which should be processed and are not used repeatedly in the preamble.</p> </dd> 
<dt><b>--exclude-mboxsafecmd=exclude-file</b> or <b>--exclude-mboxsafecmd=&quot;cmd1,cmd2,...&quot;</b></dt> 
 
<dt><b>--append-mboxsafecmd=append-file</b> or <b>--append-mboxsafecmd=&quot;cmd1,cmd2,...&quot;</b></dt> 
<dd>Define safe commands, which additionally need to be protected by encapsulating in an &quot;\mbox{..}&quot;. This is sometimes needed to get around incompatibilities between external packages and the ulem package, which is used for highlighting in the default style UNDERLINE as well as CULINECHBAR CFONTSTRIKE</dd> 
<dt><b>--config var1=val1,var2=val2,...</b> or <b>-c var1=val1,..</b></dt> 
 
<dt><b>-c configfile</b></dt> 
<dd>Set configuration variables. The option can be repeated to set different variables (as an alternative to the comma-separated list). Available variables (see below for further explanations): <p>&quot;ARRENV&quot; (RegEx)</p> <p>&quot;COUNTERCMD&quot; (RegEx)</p> <p>&quot;CUSTODIFCMD&quot; (RegEx)</p> <p>&quot;FLOATENV&quot; (RegEx)</p> <p>&quot;ITEMCMD&quot; (RegEx)</p> <p>&quot;LISTENV&quot; (RegEx)</p> <p>&quot;MATHARRENV&quot; (RegEx)</p> <p>&quot;MATHARRREPL&quot; (String)</p> <p>&quot;MATHENV&quot; (RegEx)</p> <p>&quot;MATHREPL&quot; (String)</p> <p>&quot;MINWORDSBLOCK&quot; (Integer)</p> <p>&quot;PICTUREENV&quot; (RegEx)</p> <p>&quot;SCALEDELGRAPHICS&quot; (Float)</p> </dd> 
<dt><b>--add-to-config varenv1=pattern1,varenv2=pattern2,...</b></dt> 
<dd>For configuration variables, which are a regular expression (essentially those ending in ENV, COUNTERCMD and CUSTOMDIFCMD, see list above) this option provides an alternative way to modify the configuration variables. Instead of setting the complete pattern, with this option it is possible to add an alternative pattern. &quot;varenv&quot; must be one of the variables listed above that take a regular expression as argument, and pattern is any regular expression (which might need to be protected from the shell by quotation). Several patterns can be added at once by using semi-colons to separate them, e.g. &quot;--add-to-config &quot;LISTENV=myitemize;myenumerate,COUNTERCMD=endnote&quot;&quot;</dd> 
<dt><b>--show-safecmd</b></dt> 
<dd>Print list of RegEx matching and excluding safe commands.</dd> 
<dt><b>--show-textcmd</b></dt> 
<dd>Print list of RegEx matching and excluding commands with text argument.</dd> 
<dt><b>--show-config</b></dt> 
<dd>Show values of configuration variables.</dd> 
<dt><b>--show-all</b></dt> 
<dd>Combine all --show commands. <p>NB For all --show commands, no &quot;old.tex&quot; or &quot;new.tex&quot; file needs to be specified, and no differencing takes place.</p> </dd>
</dl> <h3>Other configuration options:</h3>
<dl> 
<dt><b>--allow-spaces</b></dt> 
<dd>Allow spaces between bracketed or braced arguments to commands. Note that this option might have undesirable side effects (unrelated scope might get lumpeded with preceding commands) so should only be used if the default produces erroneous results. (Default requires arguments to directly follow each other without intervening spaces).</dd> 
<dt><b>--math-markup=level</b></dt> 
<dd>Determine granularity of markup in displayed math environments: Possible values for level are (both numerical and text labels are acceptable): <p>&quot;off&quot; or 0: suppress markup for math environments. Deleted equations will not appear in diff file. This mode can be used if all the other modes cause invalid latex code.</p> <p>&quot;whole&quot; or 1: Differencing on the level of whole equations. Even trivial changes to equations cause the whole equation to be marked changed. This mode can be used if processing in coarse or fine mode results in invalid latex code.</p> <p>&quot;coarse&quot; or 2: Detect changes within equations marked up with a coarse granularity; changes in equation type (e.g.displaymath to equation) appear as a change to the complete equation. This mode is recommended for situations where the content and order of some equations are still being changed. [Default]</p> <p>&quot;fine&quot; or 3: Detect small change in equations and mark up at fine granularity. This mode is most suitable, if only minor changes to equations are expected, e.g. correction of typos.</p> </dd> 
<dt><b>--graphics-markup=level</b></dt> 
<dd> <pre> Change highlight style for graphics embedded with C&lt;\includegraphics&gt; commands.
    </pre> <p>Possible values for level:</p> <p>&quot;none&quot;, &quot;off&quot; or 0: no highlighting for figures</p> <p>&quot;new-only&quot; or 1: surround newly added or changed figures with a blue frame [Default if graphicx package loaded]</p> <p>&quot;both&quot; or 2: highlight new figures with a blue frame and show deleted figures at reduced scale, and crossed out with a red diagonal cross. Use configuration variable SCALEDELGRAPHICS to set size of deleted figures.</p> <p>Note that changes to the optional parameters will make the figure appear as changed to latexdiff, and this figure will thus be highlighted.</p> <p>In some circumstances &quot;Misplaced \noalign&quot; error can occur if there are certain types of changes in tables. In this case please use &quot;--graphics-markup=none&quot; as a work-around.</p> </dd> 
<dt><b>--disable-citation-markup</b> or <b>--disable-auto-mbox</b></dt> 
<dd>Suppress citation markup and markup of other vulnerable commands in styles using ulem (UNDERLINE,FONTSTRIKE, CULINECHBAR) (the two options are identical and are simply aliases)</dd> 
<dt><b>--enable-citation-markup</b> or <b>--enforce-auto-mbox</b></dt> 
<dd>Protect citation commands and other vulnerable commands in changed sections with &quot;\mbox&quot; command, i.e. use default behaviour for ulem package for other packages (the two options are identical and are simply aliases)</dd>
</dl> <h3>Miscellaneous</h3>
<dl> 
<dt><b>--verbose</b> or <b>-V</b></dt> 
<dd>Output various status information to stderr during processing. Default is to work silently.</dd> 
<dt><b>--driver=type</b></dt> 
<dd>Choose driver for changebar package (only relevant for styles using <br/> changebar: CCHANGEBAR CFONTCHBAR CULINECHBAR CHANGEBAR). Possible drivers are listed in changebar manual, e.g. pdftex,dvips,dvitops <br/> [Default: pdftex]</dd> 
<dt><b>--ignore-warnings</b></dt> 
<dd>Suppress warnings about inconsistencies in length between input and parsed strings and missing characters. These warning messages are often related to non-standard latex or latex constructions with a syntax unknown to &quot;latexdiff&quot; but the resulting difference argument is often fully functional anyway, particularly if the non-standard latex only occurs in parts of the text which have not changed.</dd> 
<dt><b>--label=label</b> or <b>-L label</b></dt> 
<dd>Sets the labels used to describe the old and new files. The first use of this option sets the label describing the old file and the second use of the option sets the label for the new file, i.e. set both labels like this &quot;-L labelold -L labelnew&quot;. [Default: use the filename and modification dates for the label]</dd> 
<dt><b>--no-label</b></dt> 
<dd>Suppress inclusion of old and new file names as comment in output file</dd> 
<dt><b>--visible-label</b></dt> 
<dd>Include old and new filenames (or labels set with &quot;--label&quot; option) as visible output.</dd> 
<dt><b>--flatten</b></dt> 
<dd>Replace &quot;\input&quot; and &quot;\include&quot; commands within body by the content of the files in their argument. If &quot;\includeonly&quot; is present in the preamble, only those files are expanded into the document. However, no recursion is done, i.e. &quot;\input&quot; and &quot;\include&quot; commands within included sections are not expanded. The included files are assumed to <br/> be located in the same directories as the old and new master files, respectively, making it possible to organise files into old and new directories. --flatten is applied recursively, so inputted files can contain further &quot;\input&quot; statements. Also handles files included by the import package (&quot;\import&quot; and &quot;\subimport&quot;), and &quot;\subfile&quot; command. <p>Use of this option might result in prohibitive processing times for larger documents, and the resulting difference document no longer reflects the structure of the input documents.</p> </dd> 
<dt><b>--filter-script=filterscript</b></dt> 
<dd>Run files through this filterscript (full path preferred) before processing. The filterscript must take STDIN input and output to STDOUT. When coupled with --flatten, each file will be run through the filter as it is brought in.</dd> 
<dt><b>--ignore-filter-stderr</b></dt> 
<dd>When running with --filter-script, STDERR from the script may cause readability issues. Turn this flag on to ignore STDERR from the filter script.</dd> 
<dt><b>--help</b> or <b>-h</b></dt> 
<dd>Show help text</dd> 
<dt><b>--version</b></dt> 
<dd>Show version number</dd>
</dl> <h3>Internal options</h3>
<p>These options are mostly for automated use by latexdiff-vc. They can be used directly, but the API should be considered less stable than for the other options.</p>
<dl> 
<dt><b>--no-links</b></dt> 
<dd>Suppress generation of hyperreferences, used for minimal diffs (option --only-changes of latexdiff-vc)</dd>
</dl> <h3>Predefined styles</h3> <h3>Major types</h3>
<p>The major type determine the markup of plain text and some selected latex commands outside floats by defining the markup commands &quot;\DIFadd{...}&quot; and &quot;\DIFdel{...}&quot; .</p>
<dl> 
<dt>&quot;UNDERLINE&quot;</dt> 
<dd>Added text is wavy-underlined and blue, discarded text is struck out and red (Requires color and ulem packages). Overstriking does not work in displayed math equations such that deleted parts of equation are underlined, not struck out (this is a shortcoming inherent to the ulem package).</dd> 
<dt>&quot;CTRADITIONAL&quot;</dt> 
<dd>Added text is blue and set in sans-serif, and a red footnote is created for each discarded piece of text. (Requires color package)</dd> 
<dt>&quot;TRADITIONAL&quot;</dt> 
<dd>Like &quot;CTRADITIONAL&quot; but without the use of color.</dd> 
<dt>&quot;CFONT&quot;</dt> 
<dd>Added text is blue and set in sans-serif, and discarded text is red and very small size.</dd> 
<dt>&quot;FONTSTRIKE&quot;</dt> 
<dd>Added tex is set in sans-serif, discarded text small and struck out</dd> 
<dt>&quot;CCHANGEBAR&quot;</dt> 
<dd>Added text is blue, and discarded text is red. Additionally, the changed text is marked with a bar in the margin (Requires color and changebar packages).</dd> 
<dt>&quot;CFONTCHBAR&quot;</dt> 
<dd>Like &quot;CFONT&quot; but with additional changebars (Requires color and changebar packages).</dd> 
<dt>&quot;CULINECHBAR&quot;</dt> 
<dd>Like &quot;UNDERLINE&quot; but with additional changebars (Requires color, ulem and changebar packages).</dd> 
<dt>&quot;CHANGEBAR&quot;</dt> 
<dd>No mark up of text, but mark margins with changebars (Requires changebar package).</dd> 
<dt>&quot;INVISIBLE&quot;</dt> 
<dd>No visible markup (but generic markup commands will still be inserted.</dd> 
<dt>&quot;BOLD&quot;</dt> 
<dd>Added text is set in bold face, discarded is not shown.</dd> 
<dt>&quot;PDFCOMMENT&quot;</dt> 
<dd>The pdfcomment package is used to underline new text, and mark deletions with a PDF comment. Note that this markup might appear differently or not at all based on the pdf viewer used. The viewer with best support for pdf markup is probably acroread. This style is only recommended if the number of differences is small.</dd>
</dl> <h3>Subtypes</h3>
<p>The subtype defines the commands that are inserted at the begin and end of added or discarded blocks, irrespectively of whether these blocks contain text or commands (Defined commands: &quot;\DIFaddbegin, \DIFaddend, \DIFdelbegin, \DIFdelend&quot;)</p>
<dl> 
<dt>&quot;SAFE&quot;</dt> 
<dd>No additional markup (Recommended choice)</dd> 
<dt>&quot;MARGIN&quot;</dt> 
<dd>Mark beginning and end of changed blocks with symbols in the margin nearby (using the standard &quot;\marginpar&quot; command - note that this sometimes moves somewhat from the intended position.</dd> 
<dt>&quot;COLOR&quot;</dt> 
<dd>An alternative way of marking added passages in blue, and deleted ones in red. (It is recommeneded to use instead the main types to effect colored markup, although in some cases coloring with dvipscol can be more complete, for example with citation commands).</dd> 
<dt>&quot;DVIPSCOL&quot;</dt> 
<dd>An alternative way of marking added passages in blue, and deleted ones in red. Note that &quot;DVIPSCOL&quot; only works with the dvips converter, e.g. not pdflatex. (it is recommeneded to use instead the main types to effect colored markup, although in some cases coloring with dvipscol can be more complete).</dd> 
<dt>&quot;ZLABEL&quot;</dt> 
<dd>can be used to highlight only changed pages, but requires post-processing. It is recommend to not call this option manually but use &quot;latexdiff-vc&quot; with &quot;--only-changes&quot; option. Alternatively, use the script given within preamble of diff files made using this style.</dd> 
<dt>&quot;ONLYCHANGEDPAGE&quot;</dt> 
<dd>also highlights changed pages, without the need for post-processing, but might not work reliably if there is floating material (figures, tables).</dd> 
<dt>&quot;LABEL&quot;</dt> 
<dd>is similar to &quot;ZLABEL&quot;, but does not need the zref package and works less reliably (deprecated).</dd>
</dl> <h3>Float Types</h3>
<p>Some of the markup used in the main text might cause problems when used within floats (e.g. figures or tables). For this reason alternative versions of all markup commands are used within floats. The float type defines these alternative commands.</p>
<dl> 
<dt>&quot;FLOATSAFE&quot;</dt> 
<dd>Use identical markup for text as in the main body, but set all commands marking the begin and end of changed blocks to null-commands. You have to choose this float type if your subtype is &quot;MARGIN&quot; as &quot;\marginpar&quot; does not work properly within floats.</dd> 
<dt>&quot;TRADITIONALSAFE&quot;</dt> 
<dd>Mark additions the same way as in the main text. Deleted environments are marked by angular brackets \[ and \] and the deleted text is set in scriptscript size. This float type should always be used with the &quot;TRADITIONAL&quot; and &quot;CTRADITIONAL&quot; markup types as the \footnote command does not work properly in floating environments.</dd> 
<dt>&quot;IDENTICAL&quot;</dt> 
<dd>Make no difference between the main text and floats.</dd>
</dl> <h3>Configuration Variables</h3>
<dl> 
<dt>&quot;ARRENV&quot;</dt> 
<dd>If a match to &quot;ARRENV&quot; is found within an inline math environment within a deleted or added block, then the inlined math is surrounded by &quot;\mbox{&quot;...&quot;}&quot;. This is necessary as underlining does not work within inlined array environments. <p>[ Default: &quot;ARRENV&quot;=&quot;(?:array|[pbvBV]matrix)&quot; </p> </dd> 
<dt>&quot;COUNTERCMD&quot;</dt> 
<dd>If a command in a deleted block which is also in the textcmd list matches &quot;COUNTERCMD&quot; then an additional command &quot;\addtocounter{&quot;<i>cntcmd</i>&quot;}{-1}&quot;, where <i>cntcmd</i> is the matching command, is appended in the diff file such that the numbering in the diff file remains synchronized with the numbering in the new file. <p>[ Default: &quot;COUNTERCMD&quot;=&quot;(?:footnote|part|section|subsection&quot; ...</p> <p>&quot;|subsubsection|paragraph|subparagraph)&quot; ]</p> </dd> 
<dt>&quot;CUSTOMDIFCMD&quot;</dt> 
<dd>This option is for advanced users and allows definition of special versions of commands, which do not work as safe commands. <p>Commands in &quot;CUSTOMDIFCMD&quot; that occur in added or deleted blocks will be given an ADD or DEL prefix. The prefixed versions of the command must be defined in the preamble, either by putting them in the preamble of at least the new file, or by creating a custom preamble file (Option --preamble). For example the command &quot;\blindtext&quot; (from package blindtext) does not interact well with underlining, so that for the standard markup type, it is not satisfactory to define it as a safe command. Instead, a customised versions without underlining can be defined in the preamble:</p> <p>&quot;\newcommand{\DELblindtext}{{\color{red}\blindtext}}&quot;</p> <p>&quot;\newcommand{\ADDblindtext}{{\color{blue}\blindtext}}&quot;</p> <p>and then latexdiff should be invoked with the option &quot;-c CUSTOMDIFCMD=blindtext&quot;.</p> <p>[ Default: none ]</p> </dd> 
<dt>&quot;FLOATENV&quot;</dt> 
<dd>Environments whose name matches the regular expression in &quot;FLOATENV&quot; are considered floats. Within these environments, the <i>latexdiff</i> markup commands are replaced by their FL variaties. <p>[ Default: &quot;(?:figure|table|plate)[\w\d*@]*&quot; ]</p> </dd> 
<dt>&quot;ITEMCMD&quot;</dt> 
<dd>Commands representing new item line with list environments. <p>[ Default: \&quot;item&quot; ]</p> </dd> 
<dt>&quot;LISTENV&quot;</dt> 
<dd>Environments whose name matches the regular expression in &quot;LISTENV&quot; are list environments. <p>[ Default: &quot;(?:itemize|enumerate|description)&quot; ]</p> </dd> 
<dt>&quot;MATHENV&quot;,&quot;MATHREPL&quot;</dt> 
<dd>If both \begin and \end for a math environment (environment name matching &quot;MATHENV&quot; or \[ and \]) are within the same deleted block, they are replaced by a \begin and \end commands for &quot;MATHREPL&quot; rather than being commented out. <p>[ Default: &quot;MATHENV&quot;=&quot;(?:displaymath|equation)&quot; , &quot;MATHREPL&quot;=&quot;displaymath&quot; ]</p> </dd> 
<dt>&quot;MATHARRENV&quot;,&quot;MATHARRREPL&quot;</dt> 
<dd>as &quot;MATHENV&quot;,&quot;MATHREPL&quot; but for equation arrays <p>[ Default: &quot;MATHARRENV&quot;=&quot;eqnarray\*?&quot; , &quot;MATHREPL&quot;=&quot;eqnarray&quot; ]</p> </dd> 
<dt>&quot;MINWORDSBLOCK&quot;</dt> 
<dd>Minimum number of tokens required to form an independent block. This value is used in the algorithm to detect changes of complete blocks by merging identical text parts of less than &quot;MINWORDSBLOCK&quot; to the preceding added and discarded parts. <p>[ Default: 3 ]</p> </dd> 
<dt>&quot;PICTUREENV&quot;</dt> 
<dd>Within environments whose name matches the regular expression in &quot;PICTUREENV&quot; all latexdiff markup is removed (in pathologic cases this might lead to inconsistent markup but this situation should be rare). <p>[ Default: &quot;(?:picture|DIFnomarkup)[\w\d*@]*&quot; ]</p> </dd> 
<dt>&quot;SCALEDELGRAPHICS&quot;</dt> 
<dd>If &quot;--graphics-markup=both&quot; is chosen, &quot;SCALEDELGRAPHICS&quot; is the factor, by which deleted figures will be scaled (i.e. 0.5 implies they are shown at half linear size). <p>[ Default: 0.5 ]</p> </dd> 
<dt>&quot;VERBATIMENV&quot;</dt> 
<dd>RegEx describing environments like verbatim, whose contents should be taken verbatim. The content of these environments will not be processed in any way: deleted content is commented out, new content is not marked up <p>[ Default: &quot;comment&quot;  ]</p> </dd> 
<dt>&quot;VERBATIMLINEENV&quot;</dt> 
<dd>RegEx describing environments like verbatim, whose contents should be taken verbatim. The content of environments described by VERBATIMLINEENV are compared in line mode, and changes are marked up using the listings package. The markup style is set based on the chosen mains markup type (Option -t), or on an analysis of the preamble. Note that &quot;listings.sty&quot; must be installed. If this file is not found the fallback solution is to treat VERBATIMLINEENV environments treated exactly the same way as VERBATIMENV environments. <p>[ Default: &quot;(?:verbatim[*]?|lstlisting&quot;  ]</p> </dd>
</dl> <h2>COMMON PROBLEMS AND FAQ</h2>
<dl> 
<dt>Citations result in overfull boxes</dt> 
<dd>There is an incompatibility between the &quot;ulem&quot; package, which &quot;latexdiff&quot; uses for underlining and striking out in the UNDERLINE style, the default style, and the way citations are generated. In order to be able to mark up citations properly, they are enclosed with an &quot;\mbox&quot; command. As mboxes cannot be broken across lines, this procedure frequently results in overfull boxes, possibly obscuring the content as it extends beyond the right margin. The same occurs for some other packages (e.g., siunitx). If this is a problem, you have two possibilities. <p>1. Use &quot;CFONT&quot; type markup (option &quot;-t CFONT&quot;): If this markup is chosen, then changed citations are no longer marked up with the wavy line (additions) or struck out (deletions), but are still highlighted in the appropriate color, and deleted text is shown with a different font. Other styles not using the &quot;ulem&quot; package will also work.</p> <p>2. Choose option &quot;--disable-citation-markup&quot; which turns off the marking up of citations: deleted citations are no longer shown, and added citations are shown without markup. (This was the default behaviour of latexdiff at versions 0.6 and older)</p> <p>For custom packages you can define the commands which need to be protected by &quot;\mbox&quot; with &quot;--append-mboxsafecmd&quot; and &quot;--excludemboxsafecmd&quot; options (submit your lists of command as feature request at github page to set the default behaviour of future versions, see section 6)</p> </dd> 
<dt>Changes in complicated mathematical equations result in latex processing errors</dt> 
<dd>Try options &quot;--math-markup=whole&quot;. If even that fails, you can turn off mark up for equations with &quot;--math-markup=off&quot;.</dd> 
<dt>How can I just show the pages where changes had been made</dt> 
<dd>Use options -&quot;-s ZLABEL&quot; (some postprocessing required) or &quot;-s ONLYCHANGEDPAGE&quot;. &quot;latexdiff-vc --ps|--pdf&quot; with &quot;--only-changes&quot; option takes care of the post-processing for you (requires zref package to be installed).</dd>
</dl> <h2>BUGS</h2>
<dl> 
<dt>Option allow-spaces not implemented entirely consistently. It breaks the rules that number and type of white space does not matter, as different numbers of inter-argument spaces are treated as significant.</dt> 

</dl>
<p>Please submit bug reports using the issue tracker of the github repository page <i>https://github.com/ftilmann/latexdiff.git</i>, or send them to <i>tilmann -- AT -- gfz-potsdam.de</i>. Include the version number of <i>latexdiff</i> (from comments at the top of the source or use <b>--version</b>). If you come across latex files that are error-free and conform to the specifications set out above, and whose differencing still does not result in error-free latex, please send me those files, ideally edited to only contain the offending passage as long as that still reproduces the problem. If your file relies on non-standard class files, you must include those. I will not look at examples where I have trouble to latex the original files.</p> <h2>SEE ALSO</h2>
<p>latexrevise, latexdiff-vc</p> <h2>PORTABILITY</h2>
<p><i>latexdiff</i> does not make use of external commands and thus should run on any platform supporting Perl 5.6 or higher. If files with encodings other than ASCII or UTF-8 are processed, Perl 5.8 or higher is required.</p>
<p>The standard version of <i>latexdiff</i> requires installation of the Perl package &quot;Algorithm::Diff&quot; (available from <i>www.cpan.org</i> - <i>http://search.cpan.org/~nedkonz/Algorithm-Diff-1.15</i>) but a stand-alone version, <i>latexdiff-so</i>, which has this package inlined, is available, too. <i>latexdiff-fast</i> requires the <i>diff</i> command to be present.</p> <h2>AUTHOR</h2>
<p>Version 1.3.2 Copyright (C) 2004-2021 Frederik Tilmann</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License Version 3</p>
<p>Contributors of fixes and additions: V. Kuhlmann, J. Paisley, N. Becker, T. Doerges, K. Huebner, T. Connors, Sebastian Gouezel and many others. Thanks to the many people who sent in bug reports, feature suggestions, and other feedback.</p>
