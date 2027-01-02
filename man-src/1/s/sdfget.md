---
title: "sdfget(1)"
name: "sdfget"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sdfget/"
description: "sdfget – Documentation Extraction Utility"
---

<p>sdfget – Documentation Extraction Utility</p> <h2>PURPOSE</h2>
<p><i>sdfget</i> extracts documentation embedded in source code.</p> <h2>USAGE</h2>
<pre> usage  : sdfget [-h[help]] [-o[out_ext]]
         [-l[log_ext]] [-O[out_dir]]
         [-f formatting_filename] [-g[get_rule]]
         [-r[rpt_file]] [-s scope] [-i]
         [-v[verbose]] file ...
purpose: extract documentation embedded in source code
version: 2.000    (SDF 2.001)
</pre>
<p>The options are:</p>

<pre> Option       Description
 -h           display help on options
 -o           output file extension
 -l           log file extension
 -O           output to input file's (or explicit) directory
 -f           filename to use when formatting the output
 -g           rule to use to get documentation
 -r           report file
 -s           scope of documentation to be extracted
 -i           only output lines not extracted
 -v           verbose mode
</pre> <h2>DESCRIPTION</h2>
<p>The -h option provides help. If it is specified without a parameter, a brief description of each option is displayed. To display the attributes for an option, specify the option letter as a parameter.</p>
<p>By default, generated output goes to standard output. To direct output to a file per input file, use the -o option to specify an extension for output files. If the -o option is specified without a parameter, an extension of <i>out</i> is assumed.</p>
<p>Likewise, error messages go to standard error by default. Use the -l option to create a log file per input file. If the -l option is specified without a parameter, an extension of <i>log</i> is assumed.</p>
<p>By default, generated output and log files are created in the current directory. Use the -O option to specify an explicit output directory. If the -O option is specified without a parameter, the input file's directory is used.</p>
<p>The -f option can be used to specify a filename to use when formatting the output. This is useful when the text is coming from the standard input stream.</p>
<p>The <i>get-rule</i> nominates the formatting of the embedded documentation to be extracted. All currently defined get-rules assume the documentation is in comment blocks in one of the following formats:</p>

<pre> &gt;&gt;section_title1::
 text of section 1, line 1
 text of section 1, line ..
 &gt;&gt;section_title2::
 text of section 2, line 1
 text of section 2, line ..
 &gt;&gt;END::
 &gt;&gt;section_title3:: text of section 3
</pre>
<p>The first form is most commonly used. In this format, the text in a section extends until the end of the current &quot;comment block&quot; or the start of the next section, whichever comes first. The second form (i.e. explicitly specifying where the section ends) is useful if you wish to add some normal comments (i.e. non-documentation) which you do not want extracted. If the text is short, the third form can be used. Regardless of the format, if a section is found which is already defined, the text of the section is concatenated onto the existing text. This permits the documentation for each entity to be specified immediately above where it is defined in the source code.</p>
<p>The -g option specifies the <i>get-rule</i> to use. The available get-rules differ on the prefix expected at the front of each line as shown below.</p>

<pre> Rule                              Prefix
 perl                              #
 cpp                               //
 c                                 * or /*
 fortran                           c (with 5 preceding spaces)
 eiffel                            --
 bat                               rem
</pre>
<p>Within C code, a trailing space is required after the characters above. For other languages, a trailing space is optional. Within FORTRAN code, the &quot;c&quot; character must be preceded by exactly 5 spaces. For other languages, zero or more whitespace characters are permitted before the characters above.</p>
<p>For example, embedded documentation within C code looks like:</p>

<pre> /* &gt;&gt;Purpose::
  * This library provides a high level interface
  * to commonly used network services.
  */
</pre>
<p>If the -g option is not specified, <i>perl</i> is the default get-rule. If the -g option is specified without a parameter, the extension in lowercase of the filename (or the <i>formatting filename</i> if the text is coming from standard input) is used to guess the get_rule as shown below.</p>

<pre> Rule                              Extensions
 cpp                               cpp, c++, cc, hpp, hpp, h, java, idl
 c                                 c
 fortran                           fortran, for, f77, f
 eiffel                            eiffel, ada
 bat                               bat, cmd
</pre>
<p>A report filename can be specified using the -r option. If the name doesn't include an extension, sdg is assumed. Reports provide a mechanism for:</p>
<ul> <li>selectively extracting sections, and</li> <li>rudimentary reformatting (e.g. to <i>SDF</i>)</li>
</ul>
<p>If no report is specified, all sections are output in the following format:</p>

<pre> section_title1
 section_text1
 section_title2
 section_text2
</pre>
<p>If -r is specified on its own, <i>default.sdg</i> is assumed. This report selects the set of sections (within the <i>SDF</i> documentation standards) which form the user documentation and formats them into <i>SDF</i>. Details on the report format are specified below. Reports are searched for in the current directory, then in the <i>stdlib</i> directory within SDF's library directory.</p>
<p>The -s option can be used to specify the scope of the documentation to be extracted. (This is an experimental feature and may change so most users should avoid using it.)</p>
<p>The -i option outputs only those lines which the get-rule did not match. This option is useful for extracting non-documentation from a file to give just the code.</p>
<p><b>Note: </b>The -r option is ignored if -i is specified.</p>
<p>The -v option enables verbose mode. This is useful for seeing which rule is being used for each file.</p> <h2>EXAMPLES</h2>
<p>To extract the user documentation from a <i>SDF</i> application written in C++ (<i>xyz</i>, say) and save it into <i>xyz.sdf</i>:</p>

<pre>      sdfget -gcpp -r -osdf xyz.cpp
</pre> <h2>LIMITATIONS AND FUTURE DIRECTIONS</h2>
<p>It would be nicer if the get-rule was always guessed from the filename extension but changing the default from perl could break existing scripts. Therefore, get-rule guessing must be explicitly enabled by specifging the -g option without a parameter.</p>
