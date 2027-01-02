---
title: "Getopt::Complete(3)"
name: "getopt-complete"
section: "3"
letter: "g"
url: "/docs/linux/man/3-getopt-complete/"
description: "Getopt::Complete – programmable shell completion for Perl apps"
---

<p>Getopt::Complete – programmable shell completion for Perl apps</p> <h2>VERSION</h2>
<p>This document describes Getopt::Complete 0.26.</p> <h2>SYNOPSIS</h2>
<p>In the Perl program "myprogram":</p><pre><code>  use Getopt::Complete (
      'frog'        =&gt; ['ribbit','urp','ugh'],
      'fraggle'     =&gt; sub { return ['rock','roll'] },
      'quiet!'      =&gt; undef,
      'name'        =&gt; undef,
      'age=n'       =&gt; undef,
      'outfile=s@'  =&gt; 'files', 
      'outdir'      =&gt; 'directories'
      'runthis'     =&gt; 'commands',
      'username'    =&gt; 'users',
      '&lt;&gt;'          =&gt; 'directories', 
  );
  print "the frog says " . $ARGS{frog} . "\n";</code></pre><p>In ~/.bashrc or ~/.bash_profile, or directly in bash:</p><pre><code>  function _getopt_complete () {
    COMPREPLY=($( COMP_CWORD=$COMP_CWORD perl `which ${COMP_WORDS[0]}` ${COMP_WORDS[@]:0} ));
  }
  complete -F _getopt_complete myprogram</code></pre><p>Thereafter in the terminal (after next login, or sourcing the updated .bashrc):</p><pre><code>  $ myprogram --f&lt;TAB&gt;
  $ myprogram --fr
  $ myprogram --fr&lt;TAB&gt;&lt;TAB&gt;
  frog fraggle
  $ myprogram --fro&lt;TAB&gt;
  $ myprogram --frog 
  $ myprogram --frog &lt;TAB&gt;
  ribbit urp ugh
  $ myprogram --frog r&lt;TAB&gt;
  $ myprogram --frog ribbit</code></pre><h2>DESCRIPTION</h2>
<p>This module makes it easy to add custom command-line completion to Perl applications. It also does additional validation of arguments, when the program is actually executed, based on completion lists.</p>
<p>Support is also present for apps which are an entry point for a hierarchy of sub-commands (in the style of cvs and git).</p>
<p>Getopt::Complete also wraps the standard options processing and exports it as a %ARGS hash at compile time, making using the arguments hassle-free.</p>
<p>The completion features currently work with the bash shell, which is the default on most Linux and Mac systems. Patches for other shells are welcome.</p> <h2>OPTIONS PROCESSING</h2>
<p>Getopt::Complete processes the command-line options at compile time.</p>
<p>The results are avaialble in the %ARGS hash, which is intended as a companion to the @ARGV array generated natively by Perl.</p>

<pre>  use Getopt::Complete (
    'mydir'     =&gt; 'd',
    'myfile'    =&gt; 'f',
    '&lt;&gt;'        =  ['monkey', 'taco', 'banana']
  );
  for $opt (keys %ARGS) {
    $val = $ARGS{$opt};
    print &quot;$opt has value $val\n&quot;;
  }
</pre>
<p>Errors in shell argumentes result in messages to STDERR via <b>warn()</b>, and cause the program to exit during &quot;use&quot; call. Getopt::Complete verifies that the option values specified match their own completion list, and will otherwise add additional errors explaining the problem.</p>
<p>The %ARGS hash is an alias for %Getopt::Complete::ARGS. The alias is not created in the caller's namespaces if a hash named %ARGS already exists with data, but the results are always available from %Getopt::Complete::ARGS.</p>
<p>They keys of the hash are the option names, minus any specifiers like &quot;=s&quot; or &quot;!&quot;. The key is only present if the option was specified on the command-line.</p>
<p>The values of the hash are the values from the command-line. For multi-value options the hash value is an arrayref.</p> <h2>OBJECT API</h2>
<p>An object $ARGS is also created in the caller's namespace (class Getopt::Complete::Args) with a more detailed API for argument interrogation. See the documentation for that module, and also for the underlying Getopt::Complete::Options module.</p>
<p>It is possible to override any part of the default process, including doing custom parsing, doing processing at run-time, and and preventing exit when there are errors.</p>
<p>See OVERRIDING COMPILE-TIME OPTION PARSING for more information.</p> <h2>PROGRAMMABLE COMPLETION BACKGROUND</h2>
<p>The bash shell supports smart completion of words when the &lt;TAB&gt; key is pressed. By default, after the program name is specified, bash will presume the word the user is typing a is a file name, and will attempt to complete the word accordingly. Where completion is ambiguous, the shell will go as far as it can and beep. Subsequent completion attempts at that position result in a list being shown of possible completions.</p>
<p>Bash can be configured to run a specific program to handle the completion task, allowing custom completions to be done for different appliations. The &quot;complete&quot; built-in bash command instructs the shell as-to how to handle tab-completion for a given command.</p>
<p>This module allows a program to be its own word-completer. It detects that the COMP_LINE and COMP_POINT environment variables are set, indicating that it is being used as a completion program, and responds by returning completion values suitable for the shell _instead_ of really running the application.</p>
<p>See the manual page for &quot;bash&quot;, the heading &quot;Programmable Completion&quot; for full details on the general topic.</p> <h2>HOW TO CONFIGURE PROGRAMMABLE COMPLETION</h2>
<dl> 
<dt>1.</dt> 
<dd>Put a &quot;use Getopt::Complete&quot; statement into your app as shown in the synopsis. The key-value pairs describe the command-line options available, and their completions. <p>This should be at the TOP of the app, before any real processing is done. The only modules used before it should be those needed for custom callbacks, if there are any. No code should print to standard output during compile time, or it will confuse bash.</p> <p>Subsequent code can use %ARGS or the $ARGS object to check on command-line option values.</p> <p>Existing apps using Getopt::Long should use their option spec in the use declaration instead. If they bind variables directly the code should to be updated to get values from the %ARGS hash instead.</p> </dd> 
<dt>2.</dt> 
<dd>Put the following in your .bashrc or .bash_profile:  <pre>  function _getopt_complete () {
    COMPREPLY=($( COMP_CWORD=$COMP_CWORD perl `which ${COMP_WORDS[0]}` ${COMP_WORDS[@]:0} ));
  }
  complete -F _getopt_complete myprogram
    </pre> </dd> 
<dt>3.</dt> 
<dd>New logins will automatically run the above and become aware that your program has programmable completion. For shells you already have open, run this to alert bash to your that your program has custom tab-completion.  <pre>  source ~/.bashrc
    </pre> </dd>
</dl>
<p>Type the name of your app (&quot;myprogram&quot; in the example), and experiment with using the &lt;TAB&gt; key to get various completions to test it. Every time you hit &lt;TAB&gt;, bash sets certain environment variables, and then runs your program. The Getopt::Complete module detects these variables, responds to the completion request, and then forces the program to exit before really running your regular application code.</p>
<p>IMPORTANT: Do not do steps #2 and #3 w/o doing step #1, or your application will actually run &quot;normally&quot; every time you press &lt;TAB&gt; with it on the command-line! The module will not be present to detect that this is not a &quot;real&quot; execution of the program, and you may find your program is running when it should not.</p> <h2>KEYS IN THE OPTIONS SPECIFICATION</h2>
<p>Each key in the list decribes an option which can be completed. Any key usable in a Getopt:::Long GetOptions specification works here, (except as noted in BUGS below):</p>
<dl> 
<dt>an option name</dt> 
<dd>A normal word is interpreted as an option name. The '=s' specifier is presumed if no specifier is present.  <pre>  'p1' =&gt; [...]
    </pre> </dd> 
<dt>a complete option specifier</dt> 
<dd>Any specification usable by Getopt::Long is valid as the key. For example:  <pre>  'p1=s' =&gt; [...]       # the same as just 'p1'
  'p2=s@' =&gt; [...]      # expect multiple values
    </pre> </dd> 
<dt>the '&lt;&gt;' symbol for &quot;bare arguments&quot;</dt> 
<dd>This special key specifies how to complete non-option (bare) arguments. It presumes multiple values are possible (like '=s@'): <p>Have an explicit list: <br/> '&lt;&gt;' = ['value1','value2','value3']</p> <p>Do normal file completion: <br/> '&lt;&gt;' = 'files'</p> <p>Take arbitrary values with no expectations: <br/> '&lt;&gt;' = undef</p> <p>If there is no '&lt;&gt;' key specified, bare arguments will be treated as an error.</p> </dd> 
<dt>a sub-command specifier, starting with '&gt;'</dt> 
<dd>When a key in the options specification starts with '&gt;', it indicates a that word maps to a distinct sub-command with its own options. The array to the right is itself a full options specification, following the same format as the one above it, including possible further sub-commands. <p>See SUB-COMMAND TREES for more details.</p> </dd>
</dl> <h2>VALUES IN THE OPTIONS SPECIFICATION</h2>
<p>Each value describes how the option in question should be completed.</p>
<dl> 
<dt>array reference</dt> 
<dd>An array reference expliciitly lists the valid values for the option.  <pre>  In the app:
    use Getopt::Complete (
        'color'    =&gt; ['red','green','blue'],
    );
  In the shell:
    $ myprogram --color &lt;TAB&gt;
    red green blue
    $ myprogram --color blue
    (runs with no errors)
    </pre> <p>The list of value is also used to validate the user's choice after options are processed:</p>  <pre>    myprogram --color purple
    ERROR: color has invalid value purple: select from red green blue
    </pre> <p>See below for details on how to permit values which aren't shown in completions to be used and not generate errors.</p> </dd> 
<dt>undef</dt> 
<dd>An undefined value indicates that the option is not completable. No completions will be offered by the application, though any value provided by the user will be considered valid. <p>Note that this is distinct from returning an empty arrayref from a callback, which implies that there ARE known completions but the user has failed to match any of them.</p> <p>Also note: this is the only valid completion for boolean parameters, since there is no value to specify on the command-line.</p>  <pre>  use Getopt::Complete (
    'name'      =&gt; undef,   # take --name &quot;anyting&quot; 
    'perky!'    =&gt; undef,   # take --perky or --no-perky
  );
    </pre> </dd> 
<dt>subroutine callback</dt> 
<dd>When the list of valid values must be determined dynamically, a subroutine reference or name can be specified. If a name is specified, it should be fully qualified. (If it is not, it will be presumed to refer to one of the bash builtin completions types. See BUILTIN COMPLETION TYPES below.) <p>The subroutine will be called, and is expected to return an arrayref of possiible matches. The arrayref will be treated as though it were specified directly in the specification.</p> <p>As with explicit values, an empty arrayref indicated that there are no valid matches for this option, given the other params on the command-line, and the text already typed. An undef value indicates that any value is valid for this parameter.</p> <p>Parameters to the callback are described below.</p> </dd>
</dl> <h2>WRITING SUBROUTINE CALLBACKS</h2>
<p>A subroutine callback is useful when the list of options to match must be dynamically generated.</p>
<p>It is also useful when knowing what the user has already typed helps narrow the search for valid completions, or when iterative completion needs to occur (see PARTIAL COMPLETIONS below).</p>
<p>The callback is expected to return an arrayref of valid completions. If it is empty, no completions are considered valid. If an undefined value is returned, no completions are specified, but ANY arbitrary value entered is considered valid as far as error checking is concerned.</p>
<p>The callback registered in the completion specification will receive the following parameters:</p>
<dl> 
<dt>command name</dt> 
<dd>Contains the name of the command for which options are being parsed. This is $0 in most cases, though hierarchical commands may have a name &quot;svn commit&quot; or &quot;foo bar baz&quot; etc.</dd> 
<dt>current word</dt> 
<dd>This is the word the user is trying to complete. It may be an empty string, if the user hits &lt;Tab&gt; without typing anything first.</dd> 
<dt>option name</dt> 
<dd>This is the name of the option for which we are resolving a value. It is typically ignored unless you use the same subroutine to service multiple options. <p>A value of '&lt;&gt;' indicates an unnamed argument (a.k.a &quot;bare argument&quot; or &quot;non-option&quot; argument).</p> </dd> 
<dt>other opts</dt> 
<dd>It is the hashref resulting from Getopt::Long processing of all of the OTHER arguments. This is useful when one option limits the valid values for another option. <p>In some cases, the options which should be available change depending on what other options are present, or the values available change depending on other options or their values.</p> </dd>
</dl>
<p>The environment variables COMP_LINE and COMP_POINT have the exact text of the command-line and also the exact character position, if more detail is needed in raw form than the parameters provide.</p>
<p>The return value is a list of possible matches. The callback is free to narrow its results by examining the current word, but is not required to do so. The module will always return only the appropriate matches.</p> <h3>EXAMPLE</h3>
<p>This app takes 2 parameters, one of which is dependent on the other:</p>

<pre>  use Getopt::Complete (
    type =&gt; ['names','places','things'],
    instance =&gt; sub {
            my ($command, $value, $option, $other_opts) = @_;
            if ($other_opts{type} eq 'names') {
                return [qw/larry moe curly/],
            }
            elsif ($other_opts{type} eq 'places') {
                return [qw/here there everywhere/],
            }
            elsif ($other_opts{type} eq 'things') {
                return [ query_database_matching(&quot;${value}%&quot;) ]
            }
            elsif ($otper_opts{type} eq 'surprsing') {
                # no defined list: take anything typed
                return undef;
            }
            else {
                # invalid type: no matches
                return []
            }
        }
   );
   $ myprogram --type people --instance &lt;TAB&gt;
   larry moe curly
   $ myprogram --type places --instance &lt;TAB&gt;
   here there everywhere
   $ myprogram --type surprising --instance &lt;TAB&gt;
   (no completions appear)
</pre> <h2>BUILTIN COMPLETIONS</h2>
<p>Bash has a list of built-in value types which it knows how to complete. Any of the default shell completions supported by bash's &quot;compgen&quot; are supported by this module.</p>
<p>The list of builtin types supported as-of this writing are:</p>

<pre>    files
    directories
    commands
    users
    groups
    environment
    services
    aliases
    builtins
</pre>
<p>To indicate that an argument's valid values are one of the above, use the exact string after Getopt::Complete:: as the completion callback. For example:</p>

<pre>  use Getopt::Complete (
    infile  =&gt; 'Getopt::Complete::files',       
    outdir  =&gt; 'Getopt::Complete::directories', 
    myuser  =&gt; 'Getopt::Complete::users',
  );
</pre>
<p>The full name is alissed as the single-character compgen parameter name for convenience. Further, because Getopt::Complete is the default namespace during processing, it can be omitted from callback function names.</p>
<p>The following are all equivalent. They effectively produce the same list as 'compgen -f':</p>

<pre>   file1 =&gt; \&amp;Getopt::Complete::files
   file1 =&gt; \&amp;Getopt::Complete::f
   file1 =&gt; 'Getopt::Complete::files'
   file1 =&gt; 'Getopt::Complete::f'
   file1 =&gt; 'files'
   file1 =&gt; 'f'
</pre>
<p>See Getopt::Complete::Compgen for specifics on using builtin completions.</p>
<p>See &quot;man bash&quot;, in the Programmable Complete secion, and the &quot;compgen&quot; builtin command for more details.</p> <h2>UNLISTED VALID VALUES</h2>
<p>If there are options which should not be part of completion lists, but still count as valid if passed-into the app, they can be in a final sub-array at the end. This list doesn't affect the completion system at all, just prevents errors in the ERRORS array described above.</p>

<pre>    use Getopt::Complete (
        'color'    =&gt; ['red','green','blue', ['yellow','orange']],
    );
    myprogram --color &lt;TAB&gt;
    red green blue
    myprogram --color orange
    # no errors
    myprogram --color purple
    # error
</pre> <h2>PARTIAL COMPLETIONS</h2> <h3>BASICS</h3>
<p>Any returned value ending in a &lt;TAB&gt; character (&quot;\t&quot;) will be considered a &quot;partial&quot; completion. This means that the shell will be instructed to leave the cursor at the end of that word even if there is no ambiguity in the rest of the returned list.</p>
<p>Partial completions are only usable from callbacks. From a hard-coded array of values, it would be impossible to ever fuly complete the partial completion.</p> <h3>BACKGROUND</h3>
<p>Sometimes, the entire list of completions is too big to reasonable resolve and return. The most obvious example is filename completion at the root of a large filesystem. In these cases, the completion of is handled in pieces, allowing the user to gradually &quot;drill down&quot; to the complete value directory by directory. It is even possible to hit &lt;TAB&gt; to get one completion, then hit it again and get more completion, in the case of single-sub-directory directories.</p>
<p>The Getopt::Complete module supports iterative drill-down completions from any parameter configured with a callback. It is completely valid to complete &quot;a&quot; with &quot;aa&quot; &quot;ab&quot; and &quot;ac&quot;, but then to complete &quot;ab&quot; with yet more text.</p>
<p>Unless the shell knows, however that your &quot;aa&quot;, &quot;ab&quot;, and &quot;ac&quot; completions are in fact only partial completions, an inconvenient space will be added after the word on the terminal line, as the shell happily moves on to helping the user enter the next argument.</p> <h3>DETAILS</h3>
<p>Because partial completions are indicated in Getopt::Complete by adding a &quot;\t&quot; tab character to the end of the returned string, an application can return a mix of partial and full completions, and it will respect each correctly.</p>
<p>Note: The &quot;\t&quot; is actually stripped-off before going to the shell and internal hackery is used to force the shell to not put a space where it isn't needed. This is not part of the bash programmable completion specification, but is used to simulate features typically only available with bash for builtin completions like files/directories.</p> <h2>SUB-COMMAND TREES</h2>
<p>It is common for a given application to actually be an entry point for several different tools. Popular exmples are the big version control suites (cvs,svn,svk,git), which use the form:</p>

<pre> cvs SUBCOMMAND [ARGS]
</pre>
<p>Each sub-command has its own options specification. Those may in turn have further sub-commands.</p>
<p>Sub-commands are identified by an initial '&gt;' in the options specification key. The value is interpreted as a complete, isolated options spec, using the same general syntax. This applies recursively.</p> <h3>EXAMPLE COMMAND TREE SPEC</h3>
<pre>    use Getopt::Complete (
        '&gt;animal' =&gt; [
            '&gt;dog' =&gt; [
                '&gt;bark' =&gt; [
                    'ferocity'  =&gt; ['yip','wail','ruf','grrrr'], 
                    'count'  =&gt; ['1','2','one too many'], 
                ],
                '&gt;drool' =&gt; [
                    'buckets=n' =&gt; undef, 
                    'lick'      =&gt; 'users', 
                ],
                'list!' =&gt; undef,
            ],
            '&gt;cat' =&gt; [
                '&gt;purr' =&gt; [],
                '&gt;meow' =&gt; [ 
                    'volume=n' =&gt; undef,
                    'bass' =&gt; ['low','medium','high'],
                ]
            ],
        ],
        '&gt;plant' =&gt; [
            '&gt;taters' =&gt; [
                '&gt;fry' =&gt; [
                    'greasiness'    =&gt; ['crispy','drippy'],
                    'width'         =&gt; ['fat','thin','frite'],
                ],
                '&gt;bake' =&gt; [
                    'hard!'     =&gt; undef,
                    'temp=n'    =&gt; undef,
                ],
            ],
            '&gt;dasies' =&gt; [
                '&gt;pick' =&gt; [
                    '&lt;&gt;'            =&gt; ['mine','yours','theirs'],
                ],
                '&gt;plant' =&gt; [
                    'season'        =&gt; ['winter','spring','summer','fall'],
                    'seeds=n'       =&gt; undef,
                    'deep!'         =&gt; undef,
                ]
            ]
        ]
    );
    my ($word1,$word2,$word3) = $ARGS-&gt;parent_sub_commands; 
    # (the above is also in $ARGS{'&gt;'} for non-OO access)
    # your program probably has something smarter to decide where to go 
    # for a given command
    if ($word1 eq 'animal') {
        if ($word2 eq 'dog') {
            if ($word3 eq 'bark') {
                # work with %ARGS for barking dogs...
                # ....
            }
        }
    }
    elsif ($path[0] eq 'plant') {
        ...
    }
</pre>
<p>The above example specifies two sub-commands &quot;animal&quot; and &quot;plant, each of which has its own two sub-commands, dog/cat and taters/dasies. Each of those, in turn, have two sub-commands, for a total of 8 complete commands possible, each with different arguments. Each of the 8 has thier own options specification.</p>
<p>When the program executes, the %ARGS hash contains option/value pairs for the specific command chosen. The the series of sub-command choices in $ARGS{'&gt;'}, separate from the regular bare arguments in '&lt;&gt;'. (The method name on an $ARGS object for this is &quot;parent_sub_commands&quot;, a companion to the &quot;bare_args&quot; method.</p>
<p>The method to determine the next available sub-commands is just &quot;sub_commands&quot;.)</p>
<p>Note that, since the user can hit &lt;ENTER&gt; at any time, it is possible that the parent_sub_commands will be a partial drill-down. It isn't uncommon to have something like this in place:</p>

<pre> if (my @next = $ARGS-&gt;sub_commands) {
    print STDERR &quot;Please select a sub-command:\n&quot;;
    print STDERR join(&quot;\n&quot;, @sub_commands),&quot;\n&quot;;
    exit 1;
 }
</pre>
<p>The above checking is not done automatically, since a sub-command may have further sub-commands, but still also be used directly, possibly with other option and bare arguments.</p> <h2>THE LONE DASH</h2>
<p>A lone dash is often used to represent using STDIN instead of a file for applications which otherwise take filenames.</p>
<p>This is supported by all options which complete with the &quot;files&quot; builtin, though it does not appear in completion hint displays.</p>
<p>To disable this, set $Getopt::Complete::LONE_DASH = 0.</p> <h2>OVERRIDING COMPILE-TIME OPTION PARSING</h2>
<p>Getopt::Complete makes a lot of assumptions in order to be easy to use in the default case. Here is how to override that behavior if it's not what you want.</p> <h3>OPTION 1: DOING CUSTOM ERROR HANDLING</h3>
<p>To prevent Getopt::Complete from exiting at compile time if there are errors, the EXIT_ON_ERRORS flag should be set to 0 first, at compile time, before using the Getopt::Complete module as follows:</p>

<pre> BEGIN { $Getopt:Complete::EXIT_ON_ERRORS = 0; }
</pre>
<p>This should not affect completions in any way (it will still exit if it realizes it is talking to bash, to prevent accidentally running your program).</p>
<p>Errors are retained in:</p>

<pre> $Getopt::Complete::ARGS-&gt;errors;
</pre>
<p>It is then up to the application to not run with invalid parameters.</p> <h3>OPTION 2: RE-PROCESS @ARGV</h3>
<p>This module restores @ARGV to its original state after processing, so independent option processing can be done if necessary. The full spec imported by Getopt::Complete is stored as:</p>

<pre> $Getopt::Complete::ARGS-&gt;option_specs;
</pre>
<p>This is an easy option when upgrading old applications.</p>
<p>Combined with disabling the EXIT_ON_ERROS flag above, set, you can completely ignore, or partially ignore, the options processing which happens automatically.</p> <h3>OPTION 3: CHANGING COMPILE-TIME PROCESSING</h3>
<p>You can also adjust how option processing happens inside of Getopt::Complete. Getopt::Complete wraps Getopt::Long to do the underlying option parsing. It uses GetOptions(\%h, @specification) to produce the %ARGS hash. Customization of Getopt::Long should occur in a BEGIN block before using Getopt::Complete.</p> <h3>OPTION 4: USE THE OBJECTS AND WRITE YOUR OWN LOGIC</h3>
<p>The logic in <b>import()</b> is very short, and is simple to modify. It is best to do it in a BEGIN {} block so that bash can use 'perl -c myprogram' to get completions at compile time.</p>

<pre>    BEGIN {
        my $options = Getopt::Complete::Options-&gt;new(
            'myfile' =&gt; 'f',
            'mychoice' =&gt; ['small','medium','huge']
        );
        $options-&gt;handle_shell_completion();
        my $args = Getopt::Complete::Args-&gt;new(
            options =&gt; $options,
            argv =&gt; [@ARGV]
        );
        
        if (my @errors = $ARGS-&gt;errors) {
            for my $error ($ARGS-&gt;errors) {
                chomp $error;
                warn __PACKAGE__ . ' ERROR:' . $error . &quot;\n&quot;;
            }
            exit 1;
        }
    
        # make the %ARGS available to all of the app
        $args-&gt;__install_as_default__;
        # if you also want %ARGS and $ARGS here when you're finished...
        Getopt:Complete-&gt;export_aliases(__PACKAGE__);
    };
</pre> <h2>EXTENSIVE USAGE EXAMPLE</h2>
<p>Cut-and-paste this into a script called &quot;myprogram&quot; in your path, make it executable, and then run this in the shell:</p>

<pre>  function _getopt_complete () {
    COMPREPLY=($( COMP_CWORD=$COMP_CWORD perl `which ${COMP_WORDS[0]}` ${COMP_WORDS[@]:0} ));
  }
  complete -F _getopt_complete myprogram
</pre>
<p>Then try it out. It does one of everything, besides command trees.</p>

<pre>    #!/usr/bin/env perl
    use strict;
    use warnings;
    use Getopt::Complete (
        # list the explicit values which are valid for this option
        'frog'    =&gt; ['ribbit','urp','ugh'],
        # you can add any valid Getopt::Long specification to the key on the left
        # ...if you put nothing: &quot;=s&quot; is assumed
        'names=s@' =&gt; ['eenie','meanie','miney'],
        # support for Bash &quot;compgen&quot; builtins is present with some pre-made callbacks
        'myfile'    =&gt; 'Getopt::Complete::Compgen::files',
        'mydir'     =&gt; 'Getopt::Complete::Compgen::directories',
        
        # the plain name or first letter of the compgen builtins also work
        'myfile2'   =&gt; 'files',
        'myfile3'   =&gt; 'f',
        # handle unnamed arguments from the command-line (&quot;non-option&quot; arguments) with a special key:
        '&lt;&gt;'      =&gt; ['some','raw','words'],
        # CODE callbacks allow a the completion list to be dynamically resolved 
        'fraggle' =&gt; sub { return ['rock','roll','fried fish','fried taters','fries and squid'] },
        # callbacks get extra info to help them, including the part of the
        # word already typed, and the remainder of the options already processed for context
        'type'    =&gt; ['people','places'],
        'instance'=&gt; sub {
                            my ($command, $partial_word, $option_name, $other_opts_hashref) = @_;
                            # be lazy and ignore the partial word: bash will compensate
                            if (my $type = $other_opts_hashref-&gt;{type}) {
                                if ($type eq 'people') {
                                    return [qw/larry moe curly/]
                                }
                                elsif ($type eq 'places') {
                                    return [qw/here there everywhere/],
                                }
                            }
                            return [];
                        },
        
        # undef means we don't know how to complete the value: any value specified will do
        # this will result in no shell ompletions, but will still expect a value to be entered
        'name=s'  =&gt; undef,
        # boolean values never have a completion list, and will yell if you are that foolish
        # this will give you --no-fast for free as well
        'fast!'     =&gt; undef,
    );
    use Data::Dumper;
    print &quot;The arguments are: &quot; . Dumper(\%ARGS);
</pre> <h2>DEVELOPMENT</h2>
<p>Patches are welcome.</p>

<pre> http://github.com/sakoht/Getopt--Complete-for-Perl/
 git clone git://github.com/sakoht/Getopt--Complete-for-Perl.git
</pre>
<p>As are complaints. Help us find bugs by sending an email to the address below, or using CPAN's bug tracking system:</p>

<pre> https://rt.cpan.org/
</pre>
<p>The latest version of this module is always availabe on CPAN:</p>

<pre> http://search.cpan.org/search?query=Getopt%3A%3AComplete&amp;mode=all
</pre>
<p>And is readily installable with the CPAN shell on Mac, Linux, and other Unix-like systems:</p>

<pre> sudo cpan Getopt::Complete
</pre> <h2>BUGS</h2>
<p>Completions with whitespace work, but they do so by escaping whitespace characters instead of quoting. Support should be present for completing quoted text. It should also be the default, since it is more attractive.</p>
<p>The logic to &quot;shorten&quot; the completion options shown in some cases is still in development. This means that filename completion shows full paths as options instead of just the last word in the file path.</p>
<p>Some uses of Getopt::Long will not work currently: multi-name options (though standard shortening works), +, :, %.</p>
<p>Currently this module only supports bash, though other shells could be added easily.</p>
<p>There is logic in development to have the tool possibly auto-update the user's .bashrc / .bash_profile, but this is incomplete.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>Getopt::Complete::Args</dt> 
<dd>the object API for the option/value argument set</dd> 
<dt>Getopt::Complete::Options</dt> 
<dd>the object API for the options specification</dd> 
<dt>Getopt::Complete::Compgen</dt> 
<dd>supplies builtin completions like file lists</dd> 
<dt>Getopt::Long</dt> 
<dd>the definitive options parser, wrapped by this module</dd> 
<dt>bash</dt> 
<dd>the manual page for bash has lots of info on how tab-completion works</dd>
</dl> <h2>COPYRIGHT</h2>
<p>Copyright 2010, 2011 Washington University School of Medicine</p> <h2>AUTHORS</h2>
<p>Scott Smith (sakoht at cpan .org) Nathan Nutter Andrei Benea</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p>
