---
title: "Perl::Critic(3)"
name: "perl-critic"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic/"
description: "Perl::Critic – Critique Perl source code for best-practices."
---

<p>Perl::Critic – Critique Perl source code for best-practices.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Perl::Critic;
    my $file = shift;
    my $critic = Perl::Critic-&gt;new();
    my @violations = $critic-&gt;critique($file);
    print @violations;</code></pre><h2>DESCRIPTION</h2>
<p>Perl::Critic is an extensible framework for creating and applying coding standards to Perl source code. Essentially, it is a static source code analysis engine. Perl::Critic is distributed with a number of Perl::Critic::Policy modules that attempt to enforce various coding guidelines. Most Policy modules are based on Damian Conway's book <b>Perl Best</b> <b>Practices</b>. However, Perl::Critic is <b>not</b> limited to PBP and will even support Policies that contradict Conway. You can enable, disable, and customize those Polices through the Perl::Critic interface. You can also create new Policy modules that suit your own tastes.</p>
<p>For a command-line interface to Perl::Critic, see the documentation for perlcritic. If you want to integrate Perl::Critic with your build process, Test::Perl::Critic provides an interface that is suitable for test programs. Also, Test::Perl::Critic::Progressive is useful for gradually applying coding standards to legacy code. For the ultimate convenience (at the expense of some flexibility) see the criticism pragma.</p>
<p>If you'd like to try Perl::Critic without installing anything, there is a web-service available at &lt;http://perlcritic.com&gt;. The web-service does not yet support all the configuration features that are available in the native Perl::Critic API, but it should give you a good idea of what it does.</p>
<p>Also, ActivePerl includes a very slick graphical interface to Perl-Critic called &quot;perlcritic-gui&quot;. You can get a free community edition of ActivePerl from &lt;http://www.activestate.com&gt;.</p> <h2>INTERFACE SUPPORT</h2>
<p>The &quot;Perl::Critic&quot; module is considered to be a public class. Any changes to its interface will go through a deprecation cycle.</p> <h2>CONSTRUCTOR</h2>
<dl> 
<dt>&quot;new( [ -profile =&gt; $FILE, -severity =&gt; $N, -theme =&gt; $string, -include =&gt; \@PATTERNS, -exclude =&gt; \@PATTERNS, -top =&gt; $N, -only =&gt; $B, -profile-strictness =&gt; $PROFILE_STRICTNESS_{WARN|FATAL|QUIET}, -force =&gt; $B, -verbose =&gt; $N ], -color =&gt; $B, -pager =&gt; $string, -allow-unsafe =&gt; $B, -criticism-fatal =&gt; $B)&quot;</dt> 
 
<dt>new()</dt> 
<dd>Returns a reference to a new Perl::Critic object. Most arguments are just passed directly into Perl::Critic::Config, but I have described them here as well. The default value for all arguments can be defined in your <i>.perlcriticrc</i> file. See the &quot;CONFIGURATION&quot; section for more information about that. All arguments are optional key-value pairs as follows: <p><b>-profile</b> is a path to a configuration file. If $FILE is not defined, Perl::Critic::Config attempts to find a <i>.perlcriticrc</i> configuration file in the current directory, and then in your home directory. Alternatively, you can set the &quot;PERLCRITIC&quot; environment variable to point to a file in another location. If a configuration file can't be found, or if $FILE is an empty string, then all Policies will be loaded with their default configuration. See &quot;CONFIGURATION&quot; for more information.</p> <p><b>-severity</b> is the minimum severity level. Only Policy modules that have a severity greater than $N will be applied. Severity values are integers ranging from 1 (least severe violations) to 5 (most severe violations). The default is 5. For a given &quot;-profile&quot;, decreasing the &quot;-severity&quot; will usually reveal more Policy violations. You can set the default value for this option in your <i>.perlcriticrc</i> file. Users can redefine the severity level for any Policy in their <i>.perlcriticrc</i> file. See &quot;CONFIGURATION&quot; for more information.</p> <p>If it is difficult for you to remember whether severity &quot;5&quot; is the most or least restrictive level, then you can use one of these named values:</p>  <pre>    SEVERITY NAME   ...is equivalent to...   SEVERITY NUMBER
    --------------------------------------------------------
    -severity =&gt; 'gentle'                     -severity =&gt; 5
    -severity =&gt; 'stern'                      -severity =&gt; 4
    -severity =&gt; 'harsh'                      -severity =&gt; 3
    -severity =&gt; 'cruel'                      -severity =&gt; 2
    -severity =&gt; 'brutal'                     -severity =&gt; 1
    </pre> <p>The names reflect how severely the code is criticized: a &quot;gentle&quot; criticism reports only the most severe violations, and so on down to a &quot;brutal&quot; criticism which reports even the most minor violations.</p> <p><b>-theme</b> is special expression that determines which Policies to apply based on their respective themes. For example, the following would load only Policies that have a 'bugs' AND 'pbp' theme:</p>  <pre>  my $critic = Perl::Critic-&gt;new( -theme =&gt; 'bugs &amp;&amp; pbp' );
    </pre> <p>Unless the &quot;-severity&quot; option is explicitly given, setting &quot;-theme&quot; silently causes the &quot;-severity&quot; to be set to 1. You can set the default value for this option in your <i>.perlcriticrc</i> file. See the &quot;POLICY THEMES&quot; section for more information about themes.</p> <p><b>-include</b> is a reference to a list of string @PATTERNS. Policy modules that match at least one &quot;m/$PATTERN/ixms&quot; will always be loaded, irrespective of all other settings. For example:</p>  <pre>    my $critic = Perl::Critic-&gt;new(-include =&gt; ['layout'], -severity =&gt; 4);
    </pre> <p>This would cause Perl::Critic to apply all the &quot;CodeLayout::*&quot; Policy modules even though they have a severity level that is less than 4. You can set the default value for this option in your <i>.perlcriticrc</i> file. You can also use &quot;-include&quot; in conjunction with the &quot;-exclude&quot; option. Note that &quot;-exclude&quot; takes precedence over &quot;-include&quot; when a Policy matches both patterns.</p> <p><b>-exclude</b> is a reference to a list of string @PATTERNS. Policy modules that match at least one &quot;m/$PATTERN/ixms&quot; will not be loaded, irrespective of all other settings. For example:</p>  <pre>    my $critic = Perl::Critic-&gt;new(-exclude =&gt; ['strict'], -severity =&gt; 1);
    </pre> <p>This would cause Perl::Critic to not apply the &quot;RequireUseStrict&quot; and &quot;ProhibitNoStrict&quot; Policy modules even though they have a severity level that is greater than 1. You can set the default value for this option in your <i>.perlcriticrc</i> file. You can also use &quot;-exclude&quot; in conjunction with the &quot;-include&quot; option. Note that &quot;-exclude&quot; takes precedence over &quot;-include&quot; when a Policy matches both patterns.</p> <p><b>-single-policy</b> is a string &quot;PATTERN&quot;. Only one policy that matches &quot;m/$PATTERN/ixms&quot; will be used. Policies that do not match will be excluded. This option has precedence over the &quot;-severity&quot;, &quot;-theme&quot;, &quot;-include&quot;, &quot;-exclude&quot;, and &quot;-only&quot; options. You can set the default value for this option in your <i>.perlcriticrc</i> file.</p> <p><b>-top</b> is the maximum number of Violations to return when ranked by their severity levels. This must be a positive integer. Violations are still returned in the order that they occur within the file. Unless the &quot;-severity&quot; option is explicitly given, setting &quot;-top&quot; silently causes the &quot;-severity&quot; to be set to 1. You can set the default value for this option in your <i>.perlcriticrc</i> file.</p> <p><b>-only</b> is a boolean value. If set to a true value, Perl::Critic will only choose from Policies that are mentioned in the user's profile. If set to a false value (which is the default), then Perl::Critic chooses from all the Policies that it finds at your site. You can set the default value for this option in your <i>.perlcriticrc</i> file.</p> <p><b>-profile-strictness</b> is an enumerated value, one of &quot;$PROFILE_STRICTNESS_WARN&quot; in Perl::Critic::Utils::Constants (the default), &quot;$PROFILE_STRICTNESS_FATAL&quot; in Perl::Critic::Utils::Constants, and &quot;$PROFILE_STRICTNESS_QUIET&quot; in Perl::Critic::Utils::Constants. If set to &quot;$PROFILE_STRICTNESS_FATAL&quot; in Perl::Critic::Utils::Constants, Perl::Critic will make certain warnings about problems found in a <i>.perlcriticrc</i> or file specified via the <b>-profile</b> option fatal. For example, Perl::Critic normally only &quot;warn&quot;s about profiles referring to non-existent Policies, but this value makes this situation fatal. Correspondingly, &quot;$PROFILE_STRICTNESS_QUIET&quot; in Perl::Critic::Utils::Constants makes Perl::Critic shut up about these things.</p> <p><b>-force</b> is a boolean value that controls whether Perl::Critic observes the magical &quot;## no critic&quot; annotations in your code. If set to a true value, Perl::Critic will analyze all code. If set to a false value (which is the default) Perl::Critic will ignore code that is tagged with these annotations. See &quot;BENDING THE RULES&quot; for more information. You can set the default value for this option in your <i>.perlcriticrc</i> file.</p> <p><b>-verbose</b> can be a positive integer (from 1 to 11), or a literal format specification. See Perl::Critic::Violation for an explanation of format specifications. You can set the default value for this option in your <i>.perlcriticrc</i> file.</p> <p><b>-unsafe</b> directs Perl::Critic to allow the use of Policies that are marked as &quot;unsafe&quot; by the author. Such policies may compile untrusted code or do other nefarious things.</p> <p><b>-color</b> and <b>-pager</b> are not used by Perl::Critic but is provided for the benefit of perlcritic.</p> <p><b>-criticism-fatal</b> is not used by Perl::Critic but is provided for the benefit of criticism.</p> <p><b>-color-severity-highest</b>, <b>-color-severity-high</b>, <b>-color-severity-</b> <b>medium</b>, <b>-color-severity-low</b>, and <b>-color-severity-lowest</b> are not used by Perl::Critic, but are provided for the benefit of perlcritic. Each is set to the Term::ANSIColor color specification to be used to display violations of the corresponding severity.</p> <p><b>-files-with-violations</b> and <b>-files-without-violations</b> are not used by Perl::Critic, but are provided for the benefit of perlcritic, to cause only the relevant filenames to be displayed.</p> </dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>critique( $source_code )</dt> 
<dd>Runs the $source_code through the Perl::Critic engine using all the Policies that have been loaded into this engine. If $source_code is a scalar reference, then it is treated as a string of actual Perl code. If $source_code is a reference to an instance of PPI::Document, then that instance is used directly. Otherwise, it is treated as a path to a local file containing Perl code. This method returns a list of Perl::Critic::Violation objects for each violation of the loaded Policies. The list is sorted in the order that the Violations appear in the code. If there are no violations, this method returns an empty list.</dd> 
<dt>&quot;add_policy( -policy =&gt; $policy_name, -params =&gt; \%param_hash )&quot;</dt> 
<dd>Creates a Policy object and loads it into this Critic. If the object cannot be instantiated, it will throw a fatal exception. Otherwise, it returns a reference to this Critic. <p><b>-policy</b> is the name of a Perl::Critic::Policy subclass module. The 'Perl::Critic::Policy' portion of the name can be omitted for brevity. This argument is required.</p> <p><b>-params</b> is an optional reference to a hash of Policy parameters. The contents of this hash reference will be passed into to the constructor of the Policy module. See the documentation in the relevant Policy module for a description of the arguments it supports.</p> </dd> 
<dt> policies() </dt> 
<dd>Returns a list containing references to all the Policy objects that have been loaded into this engine. Objects will be in the order that they were loaded.</dd> 
<dt> config() </dt> 
<dd>Returns the Perl::Critic::Config object that was created for or given to this Critic.</dd> 
<dt> statistics() </dt> 
<dd>Returns the Perl::Critic::Statistics object that was created for this Critic. The Statistics object accumulates data for all files that are analyzed by this Critic.</dd>
</dl> <h2>FUNCTIONAL INTERFACE</h2>
<p>For those folks who prefer to have a functional interface, The &quot;critique&quot; method can be exported on request and called as a static function. If the first argument is a hashref, its contents are used to construct a new Perl::Critic object internally. The keys of that hash should be the same as those supported by the Perl::Critic::new() method. Here are some examples:</p>

<pre>    use Perl::Critic qw(critique);
    # Use default parameters...
    @violations = critique( $some_file );
    # Use custom parameters...
    @violations = critique( {-severity =&gt; 2}, $some_file );
    # As a one-liner
    %&gt; perl -MPerl::Critic=critique -e 'print critique(shift)' some_file.pm
</pre>
<p>None of the other object-methods are currently supported as static functions. Sorry.</p> <h2>CONFIGURATION</h2>
<p>Most of the settings for Perl::Critic and each of the Policy modules can be controlled by a configuration file. The default configuration file is called <i>.perlcriticrc</i>. Perl::Critic will look for this file in the current directory first, and then in your home directory. Alternatively, you can set the &quot;PERLCRITIC&quot; environment variable to explicitly point to a different file in another location. If none of these files exist, and the &quot;-profile&quot; option is not given to the constructor, then all the modules that are found in the Perl::Critic::Policy namespace will be loaded with their default configuration.</p>
<p>The format of the configuration file is a series of INI-style blocks that contain key-value pairs separated by '='. Comments should start with '#' and can be placed on a separate line or after the name-value pairs if you desire.</p>
<p>Default settings for Perl::Critic itself can be set <b>before the first named</b> <b>block.</b> For example, putting any or all of these at the top of your configuration file will set the default value for the corresponding constructor argument.</p>

<pre>    severity  = 3                                     #Integer or named level
    only      = 1                                     #Zero or One
    force     = 0                                     #Zero or One
    verbose   = 4                                     #Integer or format spec
    top       = 50                                    #A positive integer
    theme     = (pbp || security) &amp;&amp; bugs             #A theme expression
    include   = NamingConventions ClassHierarchies    #Space-delimited list
    exclude   = Variables  Modules::RequirePackage    #Space-delimited list
    criticism-fatal = 1                               #Zero or One
    color     = 1                                     #Zero or One
    allow-unsafe = 1                                  #Zero or One
    pager     = less                                  #pager to pipe output to
</pre>
<p>The remainder of the configuration file is a series of blocks like this:</p>

<pre>    [Perl::Critic::Policy::Category::PolicyName]
    severity = 1
    set_themes = foo bar
    add_themes = baz
    maximum_violations_per_document = 57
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
<p>The names reflect how severely the code is criticized: a &quot;gentle&quot; criticism reports only the most severe violations, and so on down to a &quot;brutal&quot; criticism which reports even the most minor violations.</p>
<p>&quot;set_themes&quot; sets the theme for the Policy and overrides its default theme. The argument is a string of one or more whitespace-delimited alphanumeric words. Themes are case-insensitive. See &quot;POLICY THEMES&quot; for more information.</p>
<p>&quot;add_themes&quot; appends to the default themes for this Policy. The argument is a string of one or more whitespace-delimited words. Themes are case- insensitive. See &quot;POLICY THEMES&quot; for more information.</p>
<p>&quot;maximum_violations_per_document&quot; limits the number of Violations the Policy will return for a given document. Some Policies have a default limit; see the documentation for the individual Policies to see whether there is one. To force a Policy to not have a limit, specify &quot;no_limit&quot; or the empty string for the value of this parameter.</p>
<p>The remaining key-value pairs are configuration parameters that will be passed into the constructor for that Policy. The constructors for most Policy objects do not support arguments, and those that do should have reasonable defaults. See the documentation on the appropriate Policy module for more details.</p>
<p>Instead of redefining the severity for a given Policy, you can completely disable a Policy by prepending a '-' to the name of the module in your configuration file. In this manner, the Policy will never be loaded, regardless of the &quot;-severity&quot; given to the Perl::Critic constructor.</p>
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
    # these policies by saying `perlcritic -theme larry`
    [Modules::RequireFilenameMatchesPackage]
    add_themes = larry
    [TestingAndDebugging::RequireTestLabels]
    add_themes = larry curly moe
    #--------------------------------------------------------------
    # I do not agree with these at all, so never load them
    [-NamingConventions::Capitalization]
    [-ValuesAndExpressions::ProhibitMagicNumbers]
    #--------------------------------------------------------------
    # For all other Policies, I accept the default severity,
    # so no additional configuration is required for them.
</pre>
<p>For additional configuration examples, see the <i>perlcriticrc</i> file that is included in this <i>examples</i> directory of this distribution.</p>
<p>Damian Conway's own Perl::Critic configuration is also included in this distribution as <i>examples/perlcriticrc-conway</i>.</p> <h2>THE POLICIES</h2>
<p>A large number of Policy modules are distributed with Perl::Critic. They are described briefly in the companion document Perl::Critic::PolicySummary and in more detail in the individual modules themselves. Say &quot;perlcritic -doc PATTERN&quot; to see the perldoc for all Policy modules that match the regex &quot;m/PATTERN/ixms&quot;</p>
<p>There are a number of distributions of additional policies on CPAN. If Perl::Critic doesn't contain a policy that you want, some one may have already written it. See the &quot;SEE ALSO&quot; section below for a list of some of these distributions.</p> <h2>POLICY THEMES</h2>
<p>Each Policy is defined with one or more &quot;themes&quot;. Themes can be used to create arbitrary groups of Policies. They are intended to provide an alternative mechanism for selecting your preferred set of Policies. For example, you may wish disable a certain subset of Policies when analyzing test programs. Conversely, you may wish to enable only a specific subset of Policies when analyzing modules.</p>
<p>The Policies that ship with Perl::Critic have been broken into the following themes. This is just our attempt to provide some basic logical groupings. You are free to invent new themes that suit your needs.</p>

<pre>    THEME             DESCRIPTION
    --------------------------------------------------------------------------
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
<p>Any Policy may fit into multiple themes. Say &quot;perlcritic -list&quot; to get a listing of all available Policies and the themes that are associated with each one. You can also change the theme for any Policy in your <i>.perlcriticrc</i> file. See the &quot;CONFIGURATION&quot; section for more information about that.</p>
<p>Using the &quot;-theme&quot; option, you can create an arbitrarily complex rule that determines which Policies will be loaded. Precedence is the same as regular Perl code, and you can use parentheses to enforce precedence as well. Supported operators are:</p>

<pre>    Operator    Alternative    Example
    -----------------------------------------------------------------
    &amp;&amp;          and            'pbp &amp;&amp; core'
    ||          or             'pbp || (bugs &amp;&amp; security)'
    !           not            'pbp &amp;&amp; ! (portability || complexity)'
</pre>
<p>Theme names are case-insensitive. If the &quot;-theme&quot; is set to an empty string, then it evaluates as true all Policies.</p> <h2>BENDING THE RULES</h2>
<p>Perl::Critic takes a hard-line approach to your code: either you comply or you don't. In the real world, it is not always practical (nor even possible) to fully comply with coding standards. In such cases, it is wise to show that you are knowingly violating the standards and that you have a Damn Good Reason (DGR) for doing so.</p>
<p>To help with those situations, you can direct Perl::Critic to ignore certain lines or blocks of code by using annotations:</p>

<pre>    require 'LegacyLibaray1.pl';  ## no critic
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
<p>A bare &quot;## no critic&quot; annotation disables all the active Policies. If you wish to disable only specific Policies, add a list of Policy names as arguments, just as you would for the &quot;no strict&quot; or &quot;no warnings&quot; pragmas. For example, this would disable the &quot;ProhibitEmptyQuotes&quot; and &quot;ProhibitPostfixControls&quot; policies until the end of the block or until the next &quot;## use critic&quot; annotation (whichever comes first):</p>

<pre>    ## no critic (EmptyQuotes, PostfixControls)
    # Now exempt from ValuesAndExpressions::ProhibitEmptyQuotes
    $foo = &quot;&quot;;
    # Now exempt ControlStructures::ProhibitPostfixControls
    $barf = bar() if $foo;
    # Still subjected to ValuesAndExpression::RequireNumberSeparators
    $long_int = 10000000000;
</pre>
<p>Since the Policy names are matched against the &quot;## no critic&quot; arguments as regular expressions, you can abbreviate the Policy names or disable an entire family of Policies in one shot like this:</p>

<pre>    ## no critic (NamingConventions)
    # Now exempt from NamingConventions::Capitalization
    my $camelHumpVar = 'foo';
    # Now exempt from NamingConventions::Capitalization
    sub camelHumpSub {}
</pre>
<p>The argument list must be enclosed in parentheses or brackets and must contain one or more comma-separated barewords (e.g. don't use quotes). The &quot;## no critic&quot; annotations can be nested, and Policies named by an inner annotation will be disabled along with those already disabled an outer annotation.</p>
<p>Some Policies like &quot;Subroutines::ProhibitExcessComplexity&quot; apply to an entire block of code. In those cases, the &quot;## no critic&quot; annotation must appear on the line where the violation is reported. For example:</p>

<pre>    sub complicated_function {  ## no critic (ProhibitExcessComplexity)
        # Your code here...
    }
</pre>
<p>Policies such as &quot;Documentation::RequirePodSections&quot; apply to the entire document, in which case violations are reported at line 1.</p>
<p>Use this feature wisely. &quot;## no critic&quot; annotations should be used in the smallest possible scope, or only on individual lines of code. And you should always be as specific as possible about which Policies you want to disable (i.e. never use a bare &quot;## no critic&quot;). If Perl::Critic complains about your code, try and find a compliant solution before resorting to this feature.</p> <h2>THE Perl::Critic PHILOSOPHY</h2>
<p>Coding standards are deeply personal and highly subjective. The goal of Perl::Critic is to help you write code that conforms with a set of best practices. Our primary goal is not to dictate what those practices are, but rather, to implement the practices discovered by others. Ultimately, you make the rules -- Perl::Critic is merely a tool for encouraging consistency. If there is a policy that you think is important or that we have overlooked, we would be very grateful for contributions, or you can simply load your own private set of policies into Perl::Critic.</p> <h2>EXTENDING THE CRITIC</h2>
<p>The modular design of Perl::Critic is intended to facilitate the addition of new Policies. You'll need to have some understanding of PPI, but most Policy modules are pretty straightforward and only require about 20 lines of code. Please see the Perl::Critic::DEVELOPER file included in this distribution for a step-by-step demonstration of how to create new Policy modules.</p>
<p>If you develop any new Policy modules, feel free to send them to &quot;&lt;team@perlcritic.com&gt;&quot; and I'll be happy to consider putting them into the Perl::Critic distribution. Or if you would like to work on the Perl::Critic project directly, you can fork our repository at &lt;https://github.com/Perl-Critic/Perl-Critic.git&gt;.</p>
<p>The Perl::Critic team is also available for hire. If your organization has its own coding standards, we can create custom Policies to enforce your local guidelines. Or if your code base is prone to a particular defect pattern, we can design Policies that will help you catch those costly defects <b>before</b> they go into production. To discuss your needs with the Perl::Critic team, just contact &quot;&lt;team@perlcritic.com&gt;&quot;.</p> <h2>PREREQUISITES</h2>
<p>Perl::Critic runs on Perl back to Perl 5.10.1. It relies on the PPI module to do the heavy work of parsing Perl.</p>
<p>Perl::Critic requires the following modules:</p>
<p>B::Keywords</p>
<p>Config::Tiny</p>
<p>Exception::Class</p>
<p>File::Spec</p>
<p>File::Spec::Unix</p>
<p>File::Which</p>
<p>List::SomeUtils</p>
<p>List::Util</p>
<p>Module::Pluggable</p>
<p>Perl::Tidy</p>
<p>Pod::Spell</p>
<p>PPI</p>
<p>Pod::PlainText</p>
<p>Pod::Select</p>
<p>Pod::Usage</p>
<p>Readonly</p>
<p>Scalar::Util</p>
<p>String::Format</p>
<p>Term::ANSIColor</p>
<p>Text::ParseWords</p>
<p>version</p> <h2>CONTACTING THE DEVELOPMENT TEAM</h2>
<p>You are encouraged to subscribe to the public mailing list at &lt;https://groups.google.com/d/forum/perl-critic&gt;. At least one member of the development team is usually hanging around in &lt;irc://irc.perl.org/#perlcritic&gt; and you can follow Perl::Critic on Twitter, at &lt;https://twitter.com/perlcritic&gt;.</p> <h2>SEE ALSO</h2>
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
<p>Thanks also to the Perl Foundation for providing a grant to support Chris Dolan's project to implement twenty PBP policies. &lt;http://www.perlfoundation.org/april_1_2007_new_grant_awards&gt;</p>
<p>Thanks also to this incomplete laundry list of folks who have contributed to Perl::Critic in some way: Chris Novakovic, Isaac Gittins, Tadeusz Sośnierz, Tom Wyant, TOYAMA Nao, Bernhard Schmalhofer, Amory Meltzer, Andrew Grechkin, Daniel Mita, Gregory Oschwald, Mike O'Regan, Tom Hukins, Omer Gazit, Evan Zacks, Paul Howarth, Sawyer X, Christian Walde, Dave Rolsky, Jakub Wilk, Roy Ivy III, Oliver Trosien, Glenn Fowler, Matt Creenan, Alex Balhatchet, Sebastian Paaske Tørholm, Stuart A Johnston, Dan Book, Steven Humphrey, James Raspass, Nick Tonkin, Harrison Katz, Douglas Sims, Mark Fowler, Alan Berndt, Neil Bowers, Sergey Romanov, Gabor Szabo, Graham Knop, Mike Eldridge, David Steinbrunner, Kirk Kimmel, Guillaume Aubert, Dave Cross, Anirvan Chatterjee, Todd Rinaldo, Graham Ollis, Karen Etheridge, Jonas Brømsø, Olaf Alders, Jim Keenan, Slaven Rezić, Szymon Nieznański.</p> <h2>AUTHOR</h2>
<p>Jeffrey Ryan Thalhammer &lt;jeff@imaginative-software.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2005-2023 Imaginative Software Systems</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of this license can be found in the LICENSE file included with this module.</p>
