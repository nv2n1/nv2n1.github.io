---

title: "perlcritic(1)"
name: "perlcritic"
section: "1"
letter: "p"
url: "/docs/linux/man/1-perlcritic/"
description: "\"perlcritic\" – Command-line interface to critique Perl source."
---

<p>&quot;perlcritic&quot; – Command-line interface to critique Perl source.</p> <h2>SYNOPSIS</h2>
<pre><code>  perlcritic [-12345 | --brutal | --cruel | --harsh | --stern | --gentle]
             [--severity number | name] [{-p | --profile} file | --noprofile]
             [--top [ number ]] [--theme expression] [--include pattern]
             [--exclude pattern] [{-s | --single-policy} pattern]
             [--only | --noonly] [--profile-strictness {warn|fatal|quiet}]
             [--force | --noforce] [--statistics] [--statistics-only]
             [--count | -C] [--verbose {number | format}] [--allow-unsafe]
             [--color | --nocolor] [--pager pager] [--quiet]
             [--color-severity-highest color_specification]
             [--color-severity-high color_specification]
             [--color-severity-medium color_specification]
             [--color-severity-low color_specification]
             [--color-severity-lowest color_specification]
             [--files-with-violations | -l]
             [--files-without-violations | -L]
             [--program-extensions file_name_extension]
             {FILE | DIRECTORY | STDIN}
  perlcritic --profile-proto
  perlcritic { --list | --list-enabled | --list-themes | --doc pattern [...] }
  perlcritic { --help | --options | --man | --version }</code></pre><h2>DESCRIPTION</h2>
<p>&quot;perlcritic&quot; is a Perl source code analyzer. It is the executable front-end to the Perl::Critic engine, which attempts to identify awkward, hard to read, error-prone, or unconventional constructs in your code. Most of the rules are based on Damian Conway's book <b>Perl Best Practices</b>. However, &quot;perlcritic&quot; is <b>not</b> limited to enforcing PBP, and it will even support rules that contradict Conway. All rules can easily be configured or disabled to your liking.</p>
<p>This documentation only covers how to drive this command. For all other information, such as API reference and alternative interfaces, please see the documentation for Perl::Critic itself.</p> <h2>USAGE EXAMPLES</h2>
<p>Before getting into all the gory details, here are some basic usage examples to help get you started.</p>

<pre>    # Report only most severe violations (severity = 5)
    perlcritic YourModule.pm
    # Same as above, but read input from STDIN
    perlcritic
    # Recursively process all Perl files beneath directory
    perlcritic /some/directory
    # Report slightly less severe violations too (severity &gt;= 4)
    perlcritic -4 YourModule.pm
    # Same as above, but using named severity level
    perlcritic --stern YourModule.pm
    # Report all violations, regardless of severity (severity &gt;= 1)
    perlcritic -1 YourModule.pm
    # Same as above, but using named severity level
    perlcritic --brutal YourModule.pm
    # Report only violations of things from &quot;Perl Best Practices&quot;
    perlcritic --theme pbp YourModule.pm
    # Report top 20 most severe violations (severity &gt;= 1)
    perlcritic --top YourModule.pm
    # Report additional violations of Policies that match m/variables/xms
    perlcritic --include variables YourModule.pm
    # Use defaults from somewhere other than ~/.perlcriticrc
    perlcritic --profile project/specific/perlcriticrc YourModule.pm
</pre> <h2>ARGUMENTS</h2>
<p>The arguments are paths to the files you wish to analyze. You may specify multiple files. If an argument is a directory, &quot;perlcritic&quot; will analyze all Perl files below the directory. If no arguments are specified, then input is read from STDIN.</p> <h2>OPTIONS</h2>
<p>Option names can be abbreviated to uniqueness and can be stated with singe or double dashes, and option values can be separated from the option name by a space or '=' (as with Getopt::Long). Option names are also case-sensitive.</p>
<dl> 
<dt>&quot;--profile FILE&quot; or &quot;-p FILE&quot;</dt> 
<dd>Directs &quot;perlcritic&quot; to use a profile named by FILE rather than looking for the default <i>.perlcriticrc</i> file in the current directory or your home directory. See &quot;CONFIGURATION&quot; in Perl::Critic for more information.</dd> 
<dt>&quot;--noprofile&quot;</dt> 
<dd>Directs &quot;perlcritic&quot; not to load any configuration file, thus reverting to the default configuration for all Policies.</dd> 
<dt>&quot;--severity N&quot;</dt> 
<dd>Directs &quot;perlcritic&quot; to only apply Policies with a severity greater than &quot;N&quot;. Severity values are integers ranging from 1 (least severe) to 5 (most severe). The default is 5. For a given &quot;--profile&quot;, decreasing the &quot;--severity&quot; will usually produce more violations. You can set the default value for this option in your <i>.perlcriticrc</i> file. You can also redefine the &quot;severity&quot; for any Policy in your <i>.perlcriticrc</i> file. See &quot;CONFIGURATION&quot; for more information.</dd> 
<dt>&quot;-5 | -4 | -3 | -2 | -1&quot;</dt> 
<dd>These are numeric shortcuts for setting the &quot;--severity&quot; option. For example, &quot;-4&quot; is equivalent to &quot;--severity 4&quot;. If multiple shortcuts are specified, then the most restrictive one wins. If an explicit &quot;--severity&quot; option is also given, then all shortcut options are silently ignored. NOTE: Be careful not to put one of the number severity shortcut options immediately after the &quot;--top&quot; flag or &quot;perlcritic&quot; will interpret it as the number of violations to report.</dd> 
<dt>&quot;--severity NAME&quot;</dt> 
<dd>If it is difficult for you to remember whether severity &quot;5&quot; is the most or least restrictive level, then you can use one of these named values:  <pre>    SEVERITY NAME   ...is equivalent to...   SEVERITY NUMBER
    --------------------------------------------------------
    --severity gentle                           --severity 5
    --severity stern                            --severity 4
    --severity harsh                            --severity 3
    --severity cruel                            --severity 2
    --severity brutal                           --severity 1
    </pre> </dd> 
<dt>&quot;--gentle | --stern | --harsh | --cruel | --brutal&quot;</dt> 
<dd>These are named shortcuts for setting the &quot;--severity&quot; option. For example, &quot;--cruel&quot; is equivalent to &quot;--severity 2&quot;. If multiple shortcuts are specified, then the most restrictive one wins. If an explicit &quot;--severity&quot; option is also given, then all shortcut options are silently ignored.</dd> 
<dt>&quot;--theme RULE&quot;</dt> 
<dd>Directs &quot;perlcritic&quot; to apply only Policies with themes that satisfy the &quot;RULE&quot;. Themes are arbitrary names for groups of related policies. You can combine theme names with boolean operators to create an arbitrarily complex &quot;RULE&quot;. For example, the following would apply only Policies that have a 'bugs' AND 'pbp' theme:  <pre>    $&gt; perlcritic --theme='bugs &amp;&amp; pbp' MyModule.pm
    </pre> <p>Unless the &quot;--severity&quot; option is explicitly given, setting &quot;--theme&quot; silently causes the &quot;--severity&quot; to be set to 1. You can set the default value for this option in your <i>.perlcriticrc</i> file. See &quot;POLICY THEMES&quot; in Perl::Critic for more information about themes.</p> </dd> 
<dt>&quot;--include PATTERN&quot;</dt> 
<dd>Directs &quot;perlcritic&quot; to apply additional Policies that match the regex &quot;/PATTERN/imx&quot;. Use this option to temporarily override your profile and/or the severity settings at the command-line. For example:  <pre>    perlcritic --include=layout my_file.pl
    </pre> <p>This would cause &quot;perlcritic&quot; to apply all the &quot;CodeLayout::*&quot; policies even if they have a severity level that is less than the default level of 5, or have been disabled in your <i>.perlcriticrc</i> file. You can specify multiple &quot;--include&quot; options and you can use it in conjunction with the &quot;--exclude&quot; option. Note that &quot;--exclude&quot; takes precedence over &quot;--include&quot; when a Policy matches both patterns. You can set the default value for this option in your <i>.perlcriticrc</i> file.</p> </dd> 
<dt>&quot;--exclude PATTERN&quot;</dt> 
<dd>Directs &quot;perlcritic&quot; to not apply any Policy that matches the regex &quot;/PATTERN/imx&quot;. Use this option to temporarily override your profile and/or the severity settings at the command-line. For example:  <pre>    perlcritic --exclude=strict my_file.pl
    </pre> <p>This would cause &quot;perlcritic&quot; to not apply the &quot;RequireUseStrict&quot; and &quot;ProhibitNoStrict&quot; Policies even though they have the highest severity level. You can specify multiple &quot;--exclude&quot; options and you can use it in conjunction with the &quot;--include&quot; option. Note that &quot;--exclude&quot; takes precedence over &quot;--include&quot; when a Policy matches both patterns. You can set the default value for this option in your <i>.perlcriticrc</i> file.</p> </dd> 
<dt>&quot;--single-policy PATTERN&quot; or &quot;-s PATTERN&quot;</dt> 
<dd>Directs &quot;perlcritic&quot; to apply just one Policy module matching the regex &quot;/PATTERN/ixms&quot;, and exclude all other Policies. This option has precedence over the &quot;--severity&quot;, &quot;--theme&quot;, &quot;--include&quot;, &quot;--exclude&quot;, and &quot;--only&quot; options. For example:  <pre>    perlcritic --single-policy=nowarnings my_file.pl
    </pre> <p>This would cause &quot;perlcritic&quot; to apply just the &quot;ProhibitNoWarnings&quot; Policy, regardless of the severity level setting. No other Policies would be applied.</p> <p>This is equivalent to what one might intend by...</p>  <pre>    perlcritic --exclude=. --include=nowarnings my_file.pl
    </pre> <p>... but this won't work because the &quot;--exclude&quot; option overrides the &quot;--include&quot; option.</p> <p>The equivalent of this option can be accomplished by creating a custom profile containing only the desired policy and then running...</p>  <pre>    perlcritic --profile=customprofile --only my_file.pl
    </pre> </dd> 
<dt>&quot;--top [ N ]&quot;</dt> 
<dd>Directs &quot;perlcritic&quot; to report only the top &quot;N&quot; Policy violations in each file, ranked by their severity. If &quot;N&quot; is not specified, it defaults to 20. If the &quot;--severity&quot; option (or one of the shortcuts) is not explicitly given, the &quot;--top&quot; option implies that the minimum severity level is &quot;1&quot; (i.e. &quot;brutal&quot;). Users can redefine the severity for any Policy in their <i>.perlcriticrc</i> file. See &quot;CONFIGURATION&quot; for more information. You can set the default value for this option in your <i>.perlcriticrc</i> file. NOTE: Be careful not to put one of the severity shortcut options immediately after the &quot;--top&quot; flag or &quot;perlcritic&quot; will interpret it as the number of violations to report.</dd> 
<dt>&quot;--force&quot;</dt> 
<dd>Directs &quot;perlcritic&quot; to ignore the magical &quot;## no critic&quot; annotations in the source code. See &quot;BENDING THE RULES&quot; for more information. You can set the default value for this option in your <i>.perlcriticrc</i> file.</dd> 
<dt>&quot;--statistics&quot;</dt> 
<dd>Causes several statistics about the code being scanned and the violations found to be reported after any other output.</dd> 
<dt>&quot;--statistics-only&quot;</dt> 
<dd>Like the &quot;--statistics&quot; option, but suppresses normal output and only shows the statistics.</dd> 
<dt>&quot;--verbose N | FORMAT&quot;</dt> 
<dd>Sets the verbosity level or format for reporting violations. If given a number (&quot;N&quot;), &quot;perlcritic&quot; reports violations using one of the predefined formats described below. If given a string (&quot;FORMAT&quot;), it is interpreted to be an actual format specification. If the &quot;--verbose&quot; option is not specified, it defaults to either 4 or 5, depending on whether multiple files were given as arguments to &quot;perlcritic&quot;. You can set the default value for this option in your <i>.perlcriticrc</i> file.  <pre>    Verbosity     Format Specification
    -----------   -------------------------------------------------------
     1            &quot;%f:%l:%c:%m\n&quot;,
     2            &quot;%f: (%l:%c) %m\n&quot;,
     3            &quot;%m at %f line %l\n&quot;,
     4            &quot;%m at line %l, column %c.  %e.  (Severity: %s)\n&quot;,
     5            &quot;%f: %m at line %l, column %c.  %e.  (Severity: %s)\n&quot;,
     6            &quot;%m at line %l, near '%r'.  (Severity: %s)\n&quot;,
     7            &quot;%f: %m at line %l near '%r'.  (Severity: %s)\n&quot;,
     8            &quot;[%p] %m at line %l, column %c.  (Severity: %s)\n&quot;,
     9            &quot;[%p] %m at line %l, near '%r'.  (Severity: %s)\n&quot;,
    10            &quot;%m at line %l, column %c.\n  %p (Severity: %s)\n%d\n&quot;,
    11            &quot;%m at line %l, near '%r'.\n  %p (Severity: %s)\n%d\n&quot;
    </pre> <p>Formats are a combination of literal and escape characters similar to the way &quot;sprintf&quot; works. See String::Format for a full explanation of the formatting capabilities. Valid escape characters are:</p>  <pre>    Escape    Meaning
    -------   ------------------------------------------------------------
    %c        Column number where the violation occurred
    %d        Full diagnostic discussion of the violation
    %e        Explanation of violation or page numbers in PBP
    %F        Just the name of the file where the violation occurred.
    %f        Path to the file where the violation occurred.
    %l        Line number where the violation occurred
    %m        Brief description of the violation
    %P        Full name of the Policy module that created the violation
    %p        Name of the Policy without the Perl::Critic::Policy:: prefix
    %r        The string of source code that caused the violation
    %C        The class of the PPI::Element that caused the violation
    %s        The severity level of the violation
    </pre> <p>The purpose of these formats is to provide some compatibility with text editors that have an interface for parsing certain kinds of input. See &quot;EDITOR INTEGRATION&quot; for more information about that.</p> </dd> 
<dt>&quot;--list&quot;</dt> 
<dd>Displays a condensed listing of all the Perl::Critic::Policy modules that are found on this machine. This option lists <i>all</i> Policies, regardless of your <i>.perlcriticrc</i> or command line options. For each Policy, the name, default severity and default themes are shown.</dd> 
<dt>&quot;--list-enabled&quot;</dt> 
<dd>Displays a condensed listing of all the Perl::Critic::Policy modules that <i>would</i> be enforced, if you were actually going to critique a file with this command. This is useful when you've constructed a complicated command or modified your <i>.perlcriticrc</i> file and you want to see exactly which Policies are going to be enforced (or not enforced, as the case may be). For each Policy, the name, default severity and default themes are shown.</dd> 
<dt>&quot;--list-themes&quot;</dt> 
<dd>Displays a list of all the themes of the Perl::Critic::Policy modules that are found on this machine.</dd> 
<dt>&quot;--profile-proto&quot;</dt> 
<dd>Displays an expanded listing of all the Perl::Critic::Policy modules that are found on this machine. For each Policy, the name, default severity and default themes are shown, as well as the name of any additional parameters that the Policy supports. The format is suitable as a prototype for your <i>.perlcriticrc</i> file.</dd> 
<dt>&quot;--only&quot;</dt> 
<dd>Directs perlcritic to apply only Policies that are explicitly mentioned in your <i>.perlcriticrc</i> file. This is useful if you want to use just a small subset of Policies without having to disable all the others. You can set the default value for this option in your <i>.perlcriticrc</i> file.</dd> 
<dt>&quot;--profile-strictness {warn|fatal|quiet}&quot;</dt> 
<dd>Directs perlcritic how to treat certain recoverable problems found in a <i>.perlcriticrc</i> or file specified via the &quot;--profile&quot; option. Valid values are &quot;warn&quot; (the default), &quot;fatal&quot;, and &quot;quiet&quot;. For example, perlcritic normally only warns about profiles referring to non-existent Policies, but this option can make this situation fatal. You can set the default value for this option in your <i>.perlcriticrc</i> file.</dd> 
<dt>&quot;--count&quot;</dt> 
 
<dt>&quot;-C&quot;</dt> 
<dd>Display only the number of violations for each file. Use this feature to get a quick handle on where a large pile of code might need the most attention.</dd> 
<dt>&quot;--color&quot;</dt> 
 
<dt>&quot;--colour&quot;</dt> 
<dd>This option is on when outputting to a tty. When set, Severity 5 and 4 are colored red and yellow, respectively. Colorization only happens if Term::ANSIColor is installed. For Windows environments, Win32::Console::ANSI must also be installed. Negate this switch to disable color. You can set the default value for this option in your <i>.perlcriticrc</i> file.</dd> 
<dt>&quot;--pager PAGER_COMMAND_STRING&quot;</dt> 
<dd>If set, perlcritic will pipe it's output to the given PAGER_COMMAND_STRING. You can set the default value for this option in your <i>.perlcriticrc</i> file. <p>Setting a pager turns off color by default. You will have to turn color on explicitly. If you want color, you'll probably also want to tell your pager to display raw characters. For &quot;less&quot; and &quot;more&quot;, use the -R switch.</p> </dd> 
<dt>&quot;--color-severity-highest COLOR_SPECIFICATION&quot;</dt> 
<dd>Specifies the color to be used for highest severity violations, as a Term::ANSIColor color specification. Can also be specified as &quot;--colour- severity-highest&quot;, &quot;--color-severity-5&quot;, or &quot;--colour-severity-5&quot;.</dd> 
<dt>&quot;--color-severity-high COLOR_SPECIFICATION&quot;</dt> 
<dd>Specifies the color to be used for high severity violations, as a Term::ANSIColor color specification. Can also be specified as &quot;--colour- severity-high&quot;, &quot;--color-severity-4&quot;, or &quot;--colour-severity-4&quot;.</dd> 
<dt>&quot;--color-severity-medium COLOR_SPECIFICATION&quot;</dt> 
<dd>Specifies the color to be used for medium severity violations, as a Term::ANSIColor color specification. Can also be specified as &quot;--colour- severity-medium&quot;, &quot;--color-severity-3&quot;, or &quot;--colour-severity-3&quot;.</dd> 
<dt>&quot;--color-severity-low COLOR_SPECIFICATION&quot;</dt> 
<dd>Specifies the color to be used for low severity violations, as a Term::ANSIColor color specification. Can also be specified as &quot;--colour- severity-low&quot;, &quot;--color-severity-2&quot;, or &quot;--colour-severity-2&quot;.</dd> 
<dt>&quot;--color-severity-lowest COLOR_SPECIFICATION&quot;</dt> 
<dd>Specifies the color to be used for lowest severity violations, as a Term::ANSIColor color specification. Can also be specified as &quot;--colour- severity-lowest&quot;, &quot;--color-severity-1&quot;, or &quot;--colour-severity-1&quot;.</dd> 
<dt>&quot;--files-with-violations&quot;</dt> 
<dd>Display only the names of files with violations. Use this feature with --single-policy to find files that contain violations of a given policy. Can also be specified as &quot;--l&quot;.</dd> 
<dt>&quot;--files-without-violations&quot;</dt> 
<dd>Display only the names of files without violations. Use this feature with --single-policy to find files that do not contain violations of a given policy. Can also be specified as &quot;--L&quot;.</dd> 
<dt>&quot;--program-extensions file_name_extension&quot;</dt> 
<dd>Tell &quot;perlcritic&quot; to treat files whose names end in the given file name extension as programs, not as modules. If a leading '.' is desired it must be explicitly specified, e.g.  <pre>    --program-extensions .pl
    </pre> <p>The matching is case-sensitive, and the option may be specified as many times as desired, e.g.</p>  <pre>    --program-extensions .pl --program-extensions .cgi
    </pre> <p>The above can also be done by quoting the file name extensions:</p>  <pre>    --program-extensions '.pl .cgi'
    </pre> <p>Files whose name ends in '.PL' will always be considered programs.</p> </dd> 
<dt>&quot;--doc PATTERN&quot;</dt> 
<dd>Displays the perldoc for all Perl::Critic::Policy modules that match &quot;m/PATTERN/ixms&quot;. Since Policy modules tend to have rather long names, this just provides a more convenient way to say something like: &quot;perldoc Perl::Critic::Policy::ValuesAndExpressions::RequireUpperCaseHeredocTerminator&quot; at the command prompt.</dd> 
<dt>&quot;--allow-unsafe&quot;</dt> 
<dd>This option directs &quot;perlcritic&quot; to allow the use of Policies that have been marked as &quot;unsafe&quot;. Unsafe Policies may result in risky operations by compiling and executing the code they analyze. All the Policies that ship in the core Perl::Critic distribution are safe. However, third party Policies, such as those in the Perl::Critic::Dynamic distribution, may not be. Note that &quot;safety&quot; is honorary -- if a Policy author marks a Policy as safe, it is not a guarantee that it won't do nasty things. <b>If you don't</b> <b>trust your Policies and the code you are analyzing, then do not use this</b> <b>switch</b>.</dd> 
<dt>&quot;--quiet&quot;</dt> 
<dd>Suppress the &quot;source OK&quot; message when no violations are found.</dd> 
<dt>&quot;--help&quot;</dt> 
 
<dt>&quot;-?&quot;</dt> 
 
<dt>&quot;-H&quot;</dt> 
<dd>Displays a brief summary of options and exits.</dd> 
<dt>&quot;--options&quot;</dt> 
<dd>Displays the descriptions of the options and exits. While this output is long, it it nowhere near the length of the output of &quot;--man&quot;.</dd> 
<dt>&quot;--man&quot;</dt> 
<dd>Displays the complete &quot;perlcritic&quot; manual and exits.</dd> 
<dt>&quot;--version&quot;</dt> 
<dd>Displays the version number of &quot;perlcritic&quot; and exits.</dd>
</dl> <h2>CONFIGURATION</h2>
<p>Most of the settings for Perl::Critic and each of the Policy modules can be controlled by a configuration file. The default configuration file is called <i>.perlcriticrc</i>. &quot;perlcritic&quot; will look for this file in the current directory first, and then in your home directory. Alternatively, you can set the &quot;PERLCRITIC&quot; environment variable to explicitly point to a different file in another location. If none of these files exist, and the &quot;--profile&quot; option is not given on the command-line, then all Policies will be loaded with their default configuration.</p>
<p>The format of the configuration file is a series of INI-style blocks that contain key-value pairs separated by &quot;=&quot;. Comments should start with &quot;#&quot; and can be placed on a separate line or after the name-value pairs if you desire.</p>
<p>Default settings for perlcritic itself can be set <b>before the first named</b> <b>block.</b> For example, putting any or all of these at the top of your <i>.perlcriticrc</i> file will set the default value for the corresponding command-line argument.</p>

<pre>    severity  = 3                                     #Integer or named level
    only      = 1                                     #Zero or One
    force     = 0                                     #Zero or One
    verbose   = 4                                     #Integer or format spec
    top       = 50                                    #A positive integer
    theme     = (pbp + security) * bugs               #A theme expression
    include   = NamingConventions ClassHierarchies    #Space-delimited list
    exclude   = Variables  Modules::RequirePackage    #Space-delimited list
</pre>
<p>The remainder of the configuration file is a series of blocks like this:</p>

<pre>    [Perl::Critic::Policy::Category::PolicyName]
    severity = 1
    set_themes = foo bar
    add_themes = baz
    arg1 = value1
    arg2 = value2
</pre>
<p>&quot;Perl::Critic::Policy::Category::PolicyName&quot; is the full name of a module that implements the policy. The Policy modules distributed with Perl::Critic have been grouped into categories according to the table of contents in Damian Conway's book <b>Perl Best Practices</b>. For brevity, you can omit the 'Perl::Critic::Policy' part of the module name.</p>
<p>&quot;severity&quot; is the level of importance you wish to assign to the Policy. All Policy modules are defined with a default severity value ranging from 1 (least severe) to 5 (most severe). However, you may disagree with the default severity and choose to give it a higher or lower severity, based on your own coding philosophy. You can set the &quot;severity&quot; to an integer from 1 to 5, or use one of the equivalent names:</p>

<pre>    SEVERITY NAME ...is equivalent to... SEVERITY NUMBER
    ----------------------------------------------------
    gentle                                             5
    stern                                              4
    harsh                                              3
    cruel                                              2
    brutal                                             1
</pre>
<p>&quot;set_themes&quot; sets the theme for the Policy and overrides its default theme. The argument is a string of one or more whitespace-delimited alphanumeric words. Themes are case-insensitive. See &quot;POLICY THEMES&quot; for more information.</p>
<p>&quot;add_themes&quot; appends to the default themes for this Policy. The argument is a string of one or more whitespace-delimited words. Themes are case- insensitive. See &quot;POLICY THEMES&quot; for more information.</p>
<p>The remaining key-value pairs are configuration parameters that will be passed into the constructor of that Policy. The constructors for most Policy modules do not support arguments, and those that do should have reasonable defaults. See the documentation on the appropriate Policy module for more details.</p>
<p>Instead of redefining the severity for a given Policy, you can completely disable a Policy by prepending a '-' to the name of the module in your configuration file. In this manner, the Policy will never be loaded, regardless of the &quot;--severity&quot; given on the command line.</p>
<p>A simple configuration might look like this:</p>

<pre>    #--------------------------------------------------------------
    # I think these are really important, so always load them
    [TestingAndDebugging::RequireUseStrict]
    severity = 5
    [TestingAndDebugging::RequireUseWarnings]
    severity = 5
    #--------------------------------------------------------------
    # I think these are less important, so only load when asked
    [Variables::ProhibitPackageVars]
    severity = 2
    [ControlStructures::ProhibitPostfixControls]
    allow = if unless  # My custom configuration
    severity = cruel   # Same as &quot;severity = 2&quot;
    #--------------------------------------------------------------
    # Give these policies a custom theme.  I can activate just
    # these policies by saying &quot;perlcritic --theme 'larry || curly'&quot;
    [Modules::RequireFilenameMatchesPackage]
    add_themes = larry
    [TestingAndDebugging::RequireTestLabels]
    add_themes = curly moe
    #--------------------------------------------------------------
    # I do not agree with these at all, so never load them
    [-NamingConventions::Capitalization]
    [-ValuesAndExpressions::ProhibitMagicNumbers]
    #--------------------------------------------------------------
    # For all other Policies, I accept the default severity,
    # so no additional configuration is required for them.
</pre>
<p>Note that all policies included with the Perl::Critic distribution that have integer parameters accept underscores (&quot;_&quot;) in their values, as with Perl numeric literals. For example,</p>

<pre>    [ValuesAndExpressions::RequireNumberSeparators]
    min_value = 1_000
</pre>
<p>For additional configuration examples, see the <i>perlcriticrc</i> file that is included in this <i>examples</i> directory of this distribution.</p>
<p>Damian Conway's own Perl::Critic configuration is also included in this distribution as <i>examples/perlcriticrc-conway</i>.</p> <h2>THE POLICIES</h2>
<p>A large number of Policy modules are distributed with Perl::Critic. They are described briefly in the companion document Perl::Critic::PolicySummary and in more detail in the individual modules themselves. Say &quot;perlcritic --doc PATTERN&quot; to see the perldoc for all Policy modules that match the regex &quot;m/PATTERN/ixms&quot;</p>
<p>There are a number of distributions of additional policies on CPAN. If Perl::Critic doesn't contain a policy that you want, some one may have already written it. See &quot;SEE ALSO&quot; in Perl::Critic for a list of some of these distributions.</p> <h2>POLICY THEMES</h2>
<p>Each Policy is defined with one or more &quot;themes&quot;. Themes can be used to create arbitrary groups of Policies. They are intended to provide an alternative mechanism for selecting your preferred set of Policies. For example, you may wish disable a certain set of Policies when analyzing test programs. Conversely, you may wish to enable only a specific subset of Policies when analyzing modules.</p>
<p>The Policies that ship with Perl::Critic are have been divided into the following themes. This is just our attempt to provide some basic logical groupings. You are free to invent new themes that suit your needs.</p>

<pre>    THEME             DESCRIPTION
    ------------------------------------------------------------------------
    core              All policies that ship with Perl::Critic
    pbp               Policies that come directly from &quot;Perl Best Practices&quot;
    bugs              Policies that that prevent or reveal bugs
    certrec           Policies that CERT recommends
    certrule          Policies that CERT considers rules
    maintenance       Policies that affect the long-term health of the code
    cosmetic          Policies that only have a superficial effect
    complexity        Policies that specifically relate to code complexity
    security          Policies that relate to security issues
    tests             Policies that are specific to test programs
</pre>
<p>Say &quot;perlcritic --list&quot; to get a listing of all available policies and the themes that are associated with each one. You can also change the theme for any Policy in your <i>.perlcriticrc</i> file. See the &quot;CONFIGURATION&quot; section for more information about that.</p>
<p>Using the &quot;--theme&quot; command-line option, you can create an arbitrarily complex rule that determines which Policies to apply. Precedence is the same as regular Perl code, and you can use parentheses to enforce precedence as well. Supported operators are:</p>

<pre>    Operator    Altertative    Example
    -----------------------------------------------------------------
    &amp;&amp;          and            'pbp &amp;&amp; core'
    ||          or             'pbp || (bugs &amp;&amp; security)'
    !           not            'pbp &amp;&amp; ! (portability || complexity)'
</pre>
<p>Theme names are case-insensitive. If the &quot;--theme&quot; is set to an empty string, then it evaluates as true all Policies.</p> <h2>BENDING THE RULES</h2>
<p>Perl::Critic takes a hard-line approach to your code: either you comply or you don't. In the real world, it is not always practical (or even possible) to fully comply with coding standards. In such cases, it is wise to show that you are knowingly violating the standards and that you have a Damn Good Reason (DGR) for doing so.</p>
<p>To help with those situations, you can direct Perl::Critic to ignore certain lines or blocks of code by using annotations:</p>

<pre>  require 'LegacyLibaray1.pl';  ## no critic
  require 'LegacyLibrary2.pl';  ## no critic
  for my $element (@list) {
      ## no critic
      $foo = &quot;&quot;;               #Violates 'ProhibitEmptyQuotes'
      $barf = bar() if $foo;   #Violates 'ProhibitPostfixControls'
      #Some more evil code...
      ## use critic
      #Some good code...
      do_something($_);
  }
</pre>
<p>The &quot;## no critic&quot; annotations direct Perl::Critic to ignore the remaining lines of code until a &quot;## use critic&quot; annotation is found. If the &quot;## no critic&quot; annotation is on the same line as a code statement, then only that line of code is overlooked. To direct perlcritic to ignore the &quot;## no critic&quot; annotations, use the &quot;--force&quot; option.</p>
<p>A bare &quot;## no critic&quot; annotation disables all the active Policies. If you wish to disable only specific Policies, add a list of Policy names as arguments just as you would for the &quot;no strict&quot; or &quot;no warnings&quot; pragma. For example, this would disable the &quot;ProhibitEmptyQuotes&quot; and &quot;ProhibitPostfixControls&quot; policies until the end of the block or until the next &quot;## use critic&quot; annotation (whichever comes first):</p>

<pre>    ## no critic (EmptyQuotes, PostfixControls);
    # Now exempt from ValuesAndExpressions::ProhibitEmptyQuotes
    $foo = &quot;&quot;;
    # Now exempt ControlStructures::ProhibitPostfixControls
    $barf = bar() if $foo;
    # Still subject to ValuesAndExpression::RequireNumberSeparators
    $long_int = 10000000000;
</pre>
<p>Since the Policy names are matched against the &quot;## no critic&quot; arguments as regular expressions, you can abbreviate the Policy names or disable an entire family of Policies in one shot like this:</p>

<pre>    ## no critic (NamingConventions)
    # Now exempt from NamingConventions::Capitalization
    my $camelHumpVar = 'foo';
    # Now exempt from NamingConventions::Capitalization
    sub camelHumpSub {}
</pre>
<p>The argument list must be enclosed in parentheses and must contain one or more comma-separated barewords (i.e. don't use quotes). The &quot;## no critic&quot; annotations can be nested, and Policies named by an inner annotation will be disabled along with those already disabled an outer annotation.</p>
<p>Some Policies like &quot;Subroutines::ProhibitExcessComplexity&quot; apply to an entire block of code. In those cases, &quot;## no critic&quot; must appear on the line where the violation is reported. For example:</p>

<pre>    sub complicated_function {  ## no critic (ProhibitExcessComplexity)
        # Your code here...
    }
</pre>
<p>Some Policies like &quot;Documentation::RequirePodSections&quot; apply to the entire document, in which case violations are reported at line 1. But if the file requires a shebang line, it is impossible to put &quot;## no critic&quot; on the first line of the file. This is a known limitation and it will be addressed in a future release. As a workaround, you can disable the affected policies at the command-line or in your <i>.perlcriticrc</i> file. But beware that this will affect the analysis of <b>all</b> files.</p>
<p>Use this feature wisely. &quot;## no critic&quot; should be used in the smallest possible scope, or only on individual lines of code. And you should always be as specific as possible about which policies you want to disable (i.e. never use a bare &quot;## no critic&quot;). If Perl::Critic complains about your code, try and find a compliant solution before resorting to this feature.</p> <h2>EDITOR INTEGRATION</h2>
<p>For ease-of-use, &quot;perlcritic&quot; can be integrated with your favorite text editor. The output-formatting capabilities of &quot;perlcritic&quot; are specifically intended for use with the &quot;grep&quot; or &quot;compile&quot; modes available in editors like &quot;emacs&quot; and &quot;vim&quot;. In these modes, you can run an arbitrary command and the editor will parse the output into an interactive buffer that you can click on and jump to the relevant line of code.</p>
<p>The Perl::Critic team thanks everyone who has helped integrate Perl-Critic with their favorite editor. Your contributions in particular have made Perl- Critic a convenient and user-friendly tool for Perl developers of all stripes. We sincerely appreciate your hard work.</p> <h3>EMACS</h3>
<p>Joshua ben Jore has authored a minor-mode for emacs that allows you to run perlcritic on the current region or buffer. You can run it on demand, or configure it to run automatically when you save the buffer. The output appears in a hot-linked compiler buffer. The code and installation instructions can be found in the <i>extras</i> directory inside this distribution.</p> <h3>VIM</h3>
<p>Scott Peshak has published <i>perlchecker.vim</i>, which is available at &lt;http://www.vim.org/scripts/script.php?script_id=1731&gt;.</p> <h3>gVIM</h3>
<p>Fritz Mehner recently added support for &quot;perlcritic&quot; to his fantastic gVIM plugin. In addition to providing a very Perlish IDE, Fritz's plugin enables one-click access to &quot;perlcritic&quot; and many other very useful utilities. And all is seamlessly integrated into the editor. See &lt;http://lug.fh-swf.de/vim/vim-perl/screenshots-en.html&gt; for complete details.</p> <h3>EPIC</h3>
<p>EPIC is an open source Perl IDE based on the Eclipse platform. Features include syntax highlighting, on-the-fly syntax check, content assist, code completion, perldoc support, source formatting with Perl::Tidy, code templates, a regular expression editing tool, and integration with the Perl debugger. Recent versions of EPIC also have built-in support for Perl::Critic. At least one Perl::Critic contributor swears by EPIC. Go to &lt;http://e-p-i-c.sourceforge.net&gt; for more information about EPIC.</p> <h3>BBEdit</h3>
<p>Josh Clark has produced an excellent Perl-Critic plugin for BBEdit. See &lt;http://globalmoxie.com/projects/bbedit-perl-critic/index.shtml&gt; for download, installation, and usage instructions. Apple users rejoice!</p> <h3>Komodo</h3>
<p>Komodo is a proprietary IDE for Perl and several other dynamic languages. Starting in version 5.1.1, Komodo has built-in support for Perl-Critic, if you have the Perl::Critic and criticism modules installed. Free trial copies of Komodo can be obtained from the ActiveState website at &lt;http://www.activestate.com&gt;.</p> <h3>ActivePerl</h3>
<p>ActivePerl includes a very slick graphical interface for configuring and running Perl-Critic called &quot;perlcritic-gui&quot;. A free community edition of ActivePerl can be obtained from the ActiveState website at &lt;http://www.activestate.com&gt;.</p> <h3>Visual Studio Code</h3>
<p>Visual Studio Code is a lightweight but powerful source code editor which runs on your desktop and is available for Windows, macOS and Linux.</p>
<p>The perlcritic extension can be found here: &lt;https://marketplace.visualstudio.com/items?itemName=sfodje.perlcritic&gt;</p>
<p>The steps to install the perlcritic extension:</p>
<dl> 
<dt>1. Menu: View-&gt;Command Palette</dt> 
 
<dt>2. Type in &quot;Extensions&quot;</dt> 
 
<dt>3. Select &quot;Extensions: Install Extension&quot;</dt> 
 
<dt>4. In the search box type &quot;perlcritic&quot; and the extensions pane will open.</dt> 
 
<dt>5. perlcritic should be the first entry</dt> 
 
<dt>6. Select the &quot;install&quot; button</dt> 
 
<dt>7. Once installed go to Preferences-&gt;Settings</dt> 
 
<dt>8. Type in &quot;perlcritic&quot; in the search box</dt> 
 
<dt>9. The settings options for perlcritic will show and you configure the extension here.</dt> 
 
<dt>9a. If you want perlcritic to run automatically when the file is saved, select &quot;only critique on save&quot;.</dt> 

</dl>
<p>Open a Perl file. Save it and perlcritic should fire. There is a triangle with an exclamation point on the status bar. Click it and it will open the issues that perlcritic has found.</p> <h2>EXIT STATUS</h2>
<p>If &quot;perlcritic&quot; has any errors itself, exits with status == 1. If there are no errors, but &quot;perlcritic&quot; finds Policy violations in your source code, exits with status == 2. If there were no errors and no violations were found, exits with status == 0.</p> <h2>THE Perl::Critic PHILOSOPHY</h2>
<p>Coding standards are deeply personal and highly subjective. The goal of Perl::Critic is to help you write code that conforms with a set of best practices. Our primary goal is not to dictate what those practices are, but rather, to implement the practices discovered by others. Ultimately, you make the rules -- Perl::Critic is merely a tool for encouraging consistency. If there is a policy that you think is important or that we have overlooked, we would be very grateful for contributions, or you can simply load your own private set of policies into Perl::Critic.</p> <h2>EXTENDING THE CRITIC</h2>
<p>The modular design of Perl::Critic is intended to facilitate the addition of new Policies. You'll need to have some understanding of PPI, but most Policy modules are pretty straightforward and only require about 20 lines of code. Please see the Perl::Critic::DEVELOPER file included in this distribution for a step-by-step demonstration of how to create new Policy modules.</p>
<p>If you develop any new Policy modules, feel free to send them to &quot;&lt;team@perlcritic.com&gt;&quot; and I'll be happy to consider putting them into the Perl::Critic distribution. Or if you would like to work on the Perl::Critic project directly, you can fork our repository at &lt;https://github.com/Perl-Critic/Perl-Critic.git&gt;.</p>
<p>The Perl::Critic team is also available for hire. If your organization has its own coding standards, we can create custom Policies to enforce your local guidelines. Or if your code base is prone to a particular defect pattern, we can design Policies that will help you catch those costly defects <b>before</b> they go into production. To discuss your needs with the Perl::Critic team, just contact &quot;&lt;team@perlcritic.com&gt;&quot;.</p> <h2>CONTACTING THE DEVELOPMENT TEAM</h2>
<p>You are encouraged to subscribe to the mailing list at &lt;https://groups.google.com/d/forum/perl-critic&gt;. At least one member of the development team is usually hanging around in &lt;irc://irc.perl.org/#perlcritic&gt; and you can follow Perl::Critic on Twitter, at &lt;https://twitter.com/perlcritic&gt;.</p> <h2>SEE ALSO</h2>
<p>There are a number of distributions of additional Policies available. A few are listed here:</p>
<p>Perl::Critic::More</p>
<p>Perl::Critic::Bangs</p>
<p>Perl::Critic::Lax</p>
<p>Perl::Critic::StricterSubs</p>
<p>Perl::Critic::Swift</p>
<p>Perl::Critic::Tics</p>
<p>These distributions enable you to use Perl::Critic in your unit tests:</p>
<p>Test::Perl::Critic</p>
<p>Test::Perl::Critic::Progressive</p>
<p>There is also a distribution that will install all the Perl::Critic related modules known to the development team:</p>
<p>Task::Perl::Critic</p> <h2>BUGS</h2>
<p>Scrutinizing Perl code is hard for humans, let alone machines. If you find any bugs, particularly false-positives or false-negatives from a Perl::Critic::Policy, please submit them at &lt;https://github.com/Perl-Critic/Perl-Critic/issues&gt;. Thanks.</p> <h2>CREDITS</h2>
<p>Adam Kennedy - For creating PPI, the heart and soul of Perl::Critic.</p>
<p>Damian Conway - For writing <b>Perl Best Practices</b>, finally :)</p>
<p>Chris Dolan - For contributing the best features and Policy modules.</p>
<p>Andy Lester - Wise sage and master of all-things-testing.</p>
<p>Elliot Shank - The self-proclaimed quality freak.</p>
<p>Giuseppe Maxia - For all the great ideas and positive encouragement.</p>
<p>and Sharon, my wife - For putting up with my all-night code sessions.</p>
<p>Thanks also to the Perl Foundation for providing a grant to support Chris Dolan's project to implement twenty PBP policies. &lt;http://www.perlfoundation.org/april_1_2007_new_grant_awards&gt;</p> <h2>AUTHOR</h2>
<p>Jeffrey Ryan Thalhammer &lt;jeff@imaginative-software.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2005-2021 Imaginative Software Systems. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of this license can be found in the LICENSE file included with this module.</p>
