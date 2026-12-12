---
title: "pylint-3-4(1)"
name: "pylint-3-4"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pylint-3-4/"
description: "pylint – python code static checker"
---

<p><code>pylint</code> &#8211; python code static checker </p>
<h2>Synopsis</h2>
<p><code>pylint</code> [ <i>OPTIONS</i> ] [ <i>&lt;arguments&gt;</i> ] </p>
<h2>Description</h2>
<p><code>pylint</code> is a Python source code analyzer which looks for programming errors, helps enforcing a coding standard and sniffs for some code smells (as defined in Martin Fowler&#8217;s Refactoring book) </p>
<p> Pylint can be seen as another PyChecker since nearly all tests you can do with PyChecker can also be done with Pylint. However, Pylint offers some more features, like checking length of lines of code, checking if variable names are well-formed according to your coding standard, or checking if declared interfaces are truly implemented, and much more. </p>
<p> Additionally, it is possible to write plugins to add your own checks. </p>
<p> Pylint is shipped with &quot;pylint-gui&quot;, &quot;pyreverse&quot; (UML diagram generator) and &quot;symilar&quot; (an independent similarities checker). </p>
<h2>Options</h2>
<dl COMPACT>
<dt>--version</dt>
<dd>show program&#8217;s version number and exit</dd>
<dt>--help, -h</dt>
<dd>show this help message and exit</dd>
<dt>--long-help</dt>
<dd>more verbose help. </dd>
</dl>
<h2>Master</h2>
<dl COMPACT>
<dt>--rcfile=&lt;file&gt;</dt>
<dd>Specify a configuration file.</dd>
<dt>--init-hook=&lt;code&gt;</dt>
<dd>Python code to execute, usually for sys.path manipulation such as pygtk.require().</dd>
<dt>--errors-only, -E</dt>
<dd>In error mode, checkers without error messages are disabled and for others, only the ERROR messages are displayed, and no reports are done by default</dd>
<dt>--py3k</dt>
<dd>In Python 3 porting mode, all checkers will be disabled and only messages emitted by the porting checker will be displayed</dd>
<dt>--ignore=&lt;file&gt;[,&lt;file&gt;&#8230;]</dt>
<dd>Add files or directories to the blacklist. They should be base names, not paths. [current: CVS]</dd>
<dt>--persistent=&lt;y_or_n&gt;</dt>
<dd>Pickle collected data for later comparisons. [current: yes]</dd>
<dt>--load-plugins=&lt;modules&gt;</dt>
<dd>List of plugins (as comma separated values of python modules names) to load, usually to register additional checkers. [current: none]</dd>
<dt>--jobs=&lt;n-processes&gt;, -j &lt;n-processes&gt;</dt>
<dd>Use multiple processes to speed up Pylint. [current: 1]</dd>
<dt>--extension-pkg-whitelist=&lt;pkg[,pkg]&gt;</dt>
<dd>A comma-separated list of package or module names from where C extensions may be loaded. Extensions are loading into the active Python interpreter and may run arbitrary code [current: none] </dd>
</dl>
<h2>Commands</h2>
<dl COMPACT>
<dt>--help-msg=&lt;msg-id&gt;</dt>
<dd>Display a help message for the given message id and exit. The value may be a comma separated list of message ids.</dd>
<dt>--list-msgs</dt>
<dd>Generate pylint&#8217;s messages.</dd>
<dt>--list-conf-levels</dt>
<dd>Generate pylint&#8217;s messages.</dd>
<dt>--full-documentation</dt>
<dd>Generate pylint&#8217;s full documentation.</dd>
<dt>--generate-rcfile</dt>
<dd>Generate a sample configuration file according to the current configuration. You can put other options before this one to get them in the generated configuration. </dd>
</dl>
<h2>Messages Control</h2>
<dl COMPACT>
<dt>--confidence=&lt;levels&gt;</dt>
<dd>Only show warnings with the listed confidence levels. Leave empty to show all. Valid levels: HIGH, INFERENCE, INFERENCE_FAILURE, UNDEFINED [current: none]</dd>
<dt>--enable=&lt;msg ids&gt;, -e &lt;msg ids&gt;</dt>
<dd>Enable the message, report, category or checker with the given id(s). You can either give multiple identifier separated by comma (,) or put this option multiple time. See also the &quot;&#8211;disable&quot; option for examples.</dd>
<dt>--disable=&lt;msg ids&gt;, -d &lt;msg ids&gt;</dt>
<dd>Disable the message, report, category or checker with the given id(s). You can either give multiple identifiers separated by comma (,) or put this option multiple times (only on the command line, not in the configuration file where it should appear only once).You can also use &quot;&#8211;disable=all&quot; to disable everything first and then reenable specific checks. For example, if you want to run only the similarities checker, you can use &quot;&#8211;disable=all --enable=similarities&quot;. If you want to run only the classes checker, but have no Warning level messages displayed, use&quot;&#8211;disable=all --enable=classes --disable=W&quot; </dd>
</dl>
<h2>Reports</h2>
<dl COMPACT>
<dt>--output-format=&lt;format&gt;, -f &lt;format&gt;</dt>
<dd>Set the output format. Available formats are text, parseable, colorized, msvs (visual studio) and html. You can also give a reporter class, eg mypackage.mymodule.MyReporterClass. [current: text]</dd>
<dt>--files-output=&lt;y_or_n&gt;</dt>
<dd>Put messages in a separate file for each module / package specified on the command line instead of printing them on stdout. Reports (if any) will be written in a file name &quot;pylint_global.[txt|html]&quot;. [current: no]</dd>
<dt>--reports=&lt;y_or_n&gt;, -r &lt;y_or_n&gt;</dt>
<dd>Tells whether to display a full report or only the messages [current: yes]</dd>
<dt>--evaluation=&lt;python_expression&gt;</dt>
<dd>Python expression which should return a note less than 10 (10 is the highest note). You have access to the variables errors warning, statement which respectively contain the number of errors / warnings messages and the total number of statements analyzed. This is used by the global evaluation report (RP0004). [current: 10.0 &#8211; ((float(5 * error + warning + refactor + convention) / statement) * 10)]</dd>
<dt>--comment=&lt;y_or_n&gt;</dt>
<dd>Add a comment according to your evaluation note. This is used by the global evaluation report (RP0004). [current: no]</dd>
<dt>--msg-template=&lt;template&gt;</dt>
<dd>Template used to display messages. This is a python new-style format string used to format the message information. See doc for all details </dd>
</dl>
<h2>Exceptions</h2>
<dl COMPACT>
<dt>--overgeneral-exceptions=&lt;comma-separated class names&gt;</dt>
<dd>Exceptions that will emit a warning when being caught. Defaults to &quot;Exception&quot; [current: Exception] </dd>
</dl>
<h2>Classes</h2>
<dl COMPACT>
<dt>--ignore-iface-methods=&lt;method names&gt;</dt>
<dd>List of interface methods to ignore, separated by a comma. This is used for instance to not check methods defines in Zope&#8217;s Interface base class. [current: isImplementedBy,deferred,extends,names,namesAndDescriptions,queryDescriptionFor,getBases,getDescriptionFor,getDoc,getName,getTaggedValue,getTaggedValueTags,isEqualOrExtendedBy,setTaggedValue,isImplementedByInstancesOf,adaptWith,is_implemented_by]</dd>
<dt>--defining-attr-methods=&lt;method names&gt;</dt>
<dd>List of method names used to declare (i.e. assign) instance attributes. [current: __init__,__new__,setUp]</dd>
<dt>--valid-classmethod-first-arg=&lt;argument names&gt;</dt>
<dd>List of valid names for the first argument in a class method. [current: cls]</dd>
<dt>--valid-metaclass-classmethod-first-arg=&lt;argument names&gt;</dt>
<dd>List of valid names for the first argument in a metaclass class method. [current: mcs]</dd>
<dt>--exclude-protected=&lt;protected access exclusions&gt;</dt>
<dd>List of member names, which should be excluded from the protected access warning. [current: _asdict,_fields,_replace,_source,_make] </dd>
</dl>
<h2>Logging</h2>
<dl COMPACT>
<dt>--logging-modules=&lt;comma separated list&gt;</dt>
<dd>Logging modules to check that the string format arguments are in logging function parameter format [current: logging] </dd>
</dl>
<h2>Variables</h2>
<dl COMPACT>
<dt>--init-import=&lt;y_or_n&gt;</dt>
<dd>Tells whether we should check for unused import in __init__ files. [current: no]</dd>
<dt>--dummy-variables-rgx=&lt;regexp&gt;</dt>
<dd>A regular expression matching the name of dummy variables (i.e. expectedly not used). [current: _$|dummy]</dd>
<dt>--additional-builtins=&lt;comma separated list&gt;</dt>
<dd>List of additional names supposed to be defined in builtins. Remember that you should avoid to define new builtins when possible. [current: none]</dd>
<dt>--callbacks=&lt;callbacks&gt;</dt>
<dd>List of strings which can identify a callback function by name. A callback name must start or end with one of those strings. [current: cb_,_cb] </dd>
</dl>
<h2>Design</h2>
<dl COMPACT>
<dt>--max-args=&lt;int&gt;</dt>
<dd>Maximum number of arguments for function / method [current: 5]</dd>
<dt>--ignored-argument-names=&lt;regexp&gt;</dt>
<dd>Argument names that match this expression will be ignored. Default to name with leading underscore [current: _.*]</dd>
<dt>--max-locals=&lt;int&gt;</dt>
<dd>Maximum number of locals for function / method body [current: 15]</dd>
<dt>--max-returns=&lt;int&gt;</dt>
<dd>Maximum number of return / yield for function / method body [current: 6]</dd>
<dt>--max-branches=&lt;int&gt;</dt>
<dd>Maximum number of branch for function / method body [current: 12]</dd>
<dt>--max-statements=&lt;int&gt;</dt>
<dd>Maximum number of statements in function / method body [current: 50]</dd>
<dt>--max-parents=&lt;num&gt;</dt>
<dd>Maximum number of parents for a class (see R0901). [current: 7]</dd>
<dt>--max-attributes=&lt;num&gt;</dt>
<dd>Maximum number of attributes for a class (see R0902). [current: 7]</dd>
<dt>--min-public-methods=&lt;num&gt;</dt>
<dd>Minimum number of public methods for a class (see R0903). [current: 2]</dd>
<dt>--max-public-methods=&lt;num&gt;</dt>
<dd>Maximum number of public methods for a class (see R0904). [current: 20] </dd>
</dl>
<h2>Basic</h2>
<dl COMPACT>
<dt>--required-attributes=&lt;attributes&gt;</dt>
<dd>Required attributes for module, separated by a comma [current: none]</dd>
<dt>--bad-functions=&lt;builtin function names&gt;</dt>
<dd>List of builtins function names that should not be used, separated by a comma [current: map,filter,input]</dd>
<dt>--good-names=&lt;names&gt;</dt>
<dd>Good variable names which should always be accepted, separated by a comma [current: i,j,k,ex,Run,_]</dd>
<dt>--bad-names=&lt;names&gt;</dt>
<dd>Bad variable names which should always be refused, separated by a comma [current: foo,bar,baz,toto,tutu,tata]</dd>
<dt>--name-group=&lt;name1:name2&gt;</dt>
<dd>Colon-delimited sets of names that determine each other&#8217;s naming style when the name regexes allow several styles. [current: none]</dd>
<dt>--include-naming-hint=&lt;y_or_n&gt;</dt>
<dd>Include a hint for the correct naming format with invalid-name [current: no]</dd>
<dt>--function-rgx=&lt;regexp&gt;</dt>
<dd>Regular expression matching correct function names [current: [a-z_][a-z0-9_]{2,30}$]</dd>
<dt>--function-name-hint=&lt;string&gt;</dt>
<dd>Naming hint for function names [current: [a-z_][a-z0-9_]{2,30}$]</dd>
<dt>--variable-rgx=&lt;regexp&gt;</dt>
<dd>Regular expression matching correct variable names [current: [a-z_][a-z0-9_]{2,30}$]</dd>
<dt>--variable-name-hint=&lt;string&gt;</dt>
<dd>Naming hint for variable names [current: [a-z_][a-z0-9_]{2,30}$]</dd>
<dt>--const-rgx=&lt;regexp&gt;</dt>
<dd>Regular expression matching correct constant names [current: (([A-Z_][A-Z0-9_]*)|(__.*__))$]</dd>
<dt>--const-name-hint=&lt;string&gt;</dt>
<dd>Naming hint for constant names [current: (([A-Z_][A-Z0-9_]*)|(__.*__))$]</dd>
<dt>--attr-rgx=&lt;regexp&gt;</dt>
<dd>Regular expression matching correct attribute names [current: [a-z_][a-z0-9_]{2,30}$]</dd>
<dt>--attr-name-hint=&lt;string&gt;</dt>
<dd>Naming hint for attribute names [current: [a-z_][a-z0-9_]{2,30}$]</dd>
<dt>--argument-rgx=&lt;regexp&gt;</dt>
<dd>Regular expression matching correct argument names [current: [a-z_][a-z0-9_]{2,30}$]</dd>
<dt>--argument-name-hint=&lt;string&gt;</dt>
<dd>Naming hint for argument names [current: [a-z_][a-z0-9_]{2,30}$]</dd>
<dt>--class-attribute-rgx=&lt;regexp&gt;</dt>
<dd>Regular expression matching correct class attribute names [current: ([A-Za-z_][A-Za-z0-9_]{2,30}|(__.*__))$]</dd>
<dt>--class-attribute-name-hint=&lt;string&gt;</dt>
<dd>Naming hint for class attribute names [current: ([A-Za-z_][A-Za-z0-9_]{2,30}|(__.*__))$]</dd>
<dt>--inlinevar-rgx=&lt;regexp&gt;</dt>
<dd>Regular expression matching correct inline iteration names [current: [A-Za-z_][A-Za-z0-9_]*$]</dd>
<dt>--inlinevar-name-hint=&lt;string&gt;</dt>
<dd>Naming hint for inline iteration names [current: [A-Za-z_][A-Za-z0-9_]*$]</dd>
<dt>--class-rgx=&lt;regexp&gt;</dt>
<dd>Regular expression matching correct class names [current: [A-Z_][a-zA-Z0-9]+$]</dd>
<dt>--class-name-hint=&lt;string&gt;</dt>
<dd>Naming hint for class names [current: [A-Z_][a-zA-Z0-9]+$]</dd>
<dt>--module-rgx=&lt;regexp&gt;</dt>
<dd>Regular expression matching correct module names [current: (([a-z_][a-z0-9_]*)|([A-Z][a-zA-Z0-9]+))$]</dd>
<dt>--module-name-hint=&lt;string&gt;</dt>
<dd>Naming hint for module names [current: (([a-z_][a-z0-9_]*)|([A-Z][a-zA-Z0-9]+))$]</dd>
<dt>--method-rgx=&lt;regexp&gt;</dt>
<dd>Regular expression matching correct method names [current: [a-z_][a-z0-9_]{2,30}$]</dd>
<dt>--method-name-hint=&lt;string&gt;</dt>
<dd>Naming hint for method names [current: [a-z_][a-z0-9_]{2,30}$]</dd>
<dt>--no-docstring-rgx=&lt;regexp&gt;</dt>
<dd>Regular expression which should only match function or class names that do not require a docstring. [current: __.*__]</dd>
<dt>--docstring-min-length=&lt;int&gt;</dt>
<dd>Minimum line length for functions/classes that require docstrings, shorter ones are exempt. [current: -1] </dd>
</dl>
<h2>Miscellaneous</h2>
<dl COMPACT>
<dt>--notes=&lt;comma separated values&gt;</dt>
<dd>List of note tags to take in consideration, separated by a comma. [current: FIXME,XXX,TODO] </dd>
</dl>
<h2>Typecheck</h2>
<dl COMPACT>
<dt>--ignore-mixin-members=&lt;y_or_n&gt;</dt>
<dd>Tells whether missing members accessed in mixin class should be ignored. A mixin class is detected if its name ends with &quot;mixin&quot; (case insensitive). [current: yes]</dd>
<dt>--ignored-modules=&lt;module names&gt;</dt>
<dd>List of module names for which member attributes should not be checked (useful for modules/projects where namespaces are manipulated during runtime and thus existing member attributes cannot be deduced by static analysis [current: none]</dd>
<dt>--ignored-classes=&lt;members names&gt;</dt>
<dd>List of classes names for which member attributes should not be checked (useful for classes with attributes dynamically set). [current: SQLObject, optparse.Values, thread._local, _thread._local]</dd>
<dt>--zope=&lt;y_or_n&gt;</dt>
<dd>When zope mode is activated, add a predefined set of Zope acquired attributes to generated-members. [current: no]</dd>
<dt>--generated-members=&lt;members names&gt;</dt>
<dd>List of members which are set dynamically and missed by pylint inference system, and so shouldn&#8217;t trigger E1101 when accessed. Python regular expressions are accepted. [current: REQUEST,acl_users,aq_parent] </dd>
</dl>
<h2>Spelling</h2>
<dl COMPACT>
<dt>--spelling-dict=&lt;dict name&gt;</dt>
<dd>Spelling dictionary name. Available dictionaries: none. To make it working install python-enchant package. [current: none]</dd>
<dt>--spelling-ignore-words=&lt;comma separated words&gt;</dt>
<dd>List of comma separated words that should not be checked. [current: none]</dd>
<dt>--spelling-private-dict-file=&lt;path to file&gt;</dt>
<dd>A path to a file that contains private dictionary; one word per line. [current: none]</dd>
<dt>--spelling-store-unknown-words=&lt;y_or_n&gt;</dt>
<dd>Tells whether to store unknown words to indicated private dictionary in --spelling-private-dict-file option instead of raising a message. [current: no] </dd>
</dl>
<h2>Format</h2>
<dl COMPACT>
<dt>--max-line-length=&lt;int&gt;</dt>
<dd>Maximum number of characters on a single line. [current: 100]</dd>
<dt>--ignore-long-lines=&lt;regexp&gt;</dt>
<dd>Regexp for a line that is allowed to be longer than the limit. [current: ^*(# )?&lt;?https?://S+&gt;?$]</dd>
<dt>--single-line-if-stmt=&lt;y_or_n&gt;</dt>
<dd>Allow the body of an if to be on the same line as the test if there is no else. [current: no]</dd>
<dt>--no-space-check=NO_SPACE_CHECK</dt>
<dd>List of optional constructs for which whitespace checking is disabled [current: trailing-comma,dict-separator]</dd>
<dt>--max-module-lines=&lt;int&gt;</dt>
<dd>Maximum number of lines in a module [current: 1000]</dd>
<dt>--indent-string=&lt;string&gt;</dt>
<dd>String used as indentation unit. This is usually &quot; &quot; (4 spaces) or &quot;	&quot; (1 tab). [current: &#8216; &#8216;]</dd>
<dt>--indent-after-paren=&lt;int&gt;</dt>
<dd>Number of spaces of indent required inside a hanging or continued line. [current: 4]</dd>
<dt>--expected-line-ending-format=&lt;empty or LF or CRLF&gt;</dt>
<dd>Expected format of line ending, e.g. empty (any line ending), LF or CRLF. [current: none] </dd>
</dl>
<h2>Imports</h2>
<dl COMPACT>
<dt>--deprecated-modules=&lt;modules&gt;</dt>
<dd>Deprecated modules which should not be used, separated by a comma [current: regsub,TERMIOS,Bastion,rexec]</dd>
<dt>--import-graph=&lt;file.dot&gt;</dt>
<dd>Create a graph of every (i.e. internal and external) dependencies in the given file (report RP0402 must not be disabled) [current: none]</dd>
<dt>--ext-import-graph=&lt;file.dot&gt;</dt>
<dd>Create a graph of external dependencies in the given file (report RP0402 must not be disabled) [current: none]</dd>
<dt>--int-import-graph=&lt;file.dot&gt;</dt>
<dd>Create a graph of internal dependencies in the given file (report RP0402 must not be disabled) [current: none] </dd>
</dl>
<h2>Similarities</h2>
<dl COMPACT>
<dt>--min-similarity-lines=&lt;int&gt;</dt>
<dd>Minimum lines number of a similarity. [current: 4]</dd>
<dt>--ignore-comments=&lt;y or n&gt;</dt>
<dd>Ignore comments when computing similarities. [current: yes]</dd>
<dt>--ignore-docstrings=&lt;y or n&gt;</dt>
<dd>Ignore docstrings when computing similarities. [current: yes]</dd>
<dt>--ignore-imports=&lt;y or n&gt;</dt>
<dd>Ignore imports when computing similarities. [current: no] </dd>
</dl>
<h2>Environment Variables</h2>
<p>The following environment variables are used:<br/>
&nbsp;*&nbsp;PYLINTHOME&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<br/>
&nbsp;Path to the directory where the persistent for the run will be stored. If&nbsp; not found, it defaults to ~/.pylint.d/ or .pylint.d (in the current working directory).<br/>
&nbsp;*&nbsp;PYLINTRC&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<br/>
&nbsp;Path to the configuration file. See the documentation for the method used to search for configuration file. </p>
<h2>Output</h2>
<p>Using the default text output, the message format is :<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<br/>
&nbsp;&nbsp;MESSAGE_TYPE: LINE_NUM:[OBJECT:]&nbsp;MESSAGE&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; There are 5 kind of message types :<br/>
&nbsp;*&nbsp;(C)&nbsp;convention, for programming standard violation&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<br/>
&nbsp;*&nbsp;(R)&nbsp;refactor, for bad code smell&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<br/>
&nbsp;*&nbsp;(W)&nbsp;warning, for python specific problems&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<br/>
&nbsp;*&nbsp;(E)&nbsp;error, for probable bugs in the code&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<br/>
&nbsp;*&nbsp;(F)&nbsp;fatal, if an error occurred which prevented pylint from doing further processing. </p>
<h2>Output Status Code</h2>
<p>Pylint should leave with following status code:<br/>
&nbsp;*&nbsp;0 if everything went fine&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<br/>
&nbsp;*&nbsp;1 if a fatal message was issued&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<br/>
&nbsp;*&nbsp;2 if an error message was issued&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<br/>
&nbsp;*&nbsp;4 if a warning message was issued&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<br/>
&nbsp;*&nbsp;8 if a refactor message was issued&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<br/>
&nbsp;*&nbsp;16 if a convention message was issued&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<br/>
&nbsp;*&nbsp;32 on usage error&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; status 1 to 16 will be bit-ORed so you can know which different categories has been issued by analysing pylint output status code </p>
<h2>See Also</h2>
<p>/usr/share/doc/pythonX.Y-pylint/ </p>
<h2>Bugs</h2>
<p>Please report bugs on the project&#8217;s mailing list: mailto:code-quality [at] python.org </p>
<h2>Author</h2>
<p>Logilab &lt;python-projects [at] lists.logilab.org&gt;</p>
