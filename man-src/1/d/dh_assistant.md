---
title: "dh_assistant(1)"
name: "dh_assistant"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dh_assistant/"
description: "dh_assistant – tool for supporting debhelper tools and provide introspection"
---

<p>dh_assistant – tool for supporting debhelper tools and provide introspection</p> <h2>SYNOPSIS</h2>
<pre><code>dh_assistant command [additional options]</code></pre><h2>DESCRIPTION</h2>
<p><b>dh_assistant</b> is a debhelper program that provides introspection into the debhelper stack to assist third-party tools (e.g. linters) or third-party debhelper implementations not using the debhelper script API (e.g., because they are not written in Perl).</p> <h2>COMMANDS</h2>
<p>The <b>dh_assistant</b> supports the following commands:</p> <h3>active-compat-level (AJSON)</h3>
<p><b>Synopsis</b>: <b>dh_assistant</b> <b>active-compat-level</b></p>
<p>Outputs information about which compat level the package is using.</p>
<p>For packages without valid debhelper compatibility information (whether missing, ambiguous, not supported or simply invalid), this command operates on a &quot;best effort&quot; basis and may abort when error instead of providing data.</p>
<p>The returned JSON dictionary contains the following key-value pairs:</p>
<dl> 
<dt>active-compat-level</dt> 
<dd>The compat level that debhelper will be using. This is the same as <b>DH_COMPAT</b> when present or else <b>declared-compat-level</b>. This can be <b>null</b> when no compat level can be detected.</dd> 
<dt>declared-compat-level</dt> 
<dd>The compat level that the package declared as its default compat level. This can be <b>null</b> if the package does not declare any compat level at all.</dd> 
<dt>declared-compat-level-source</dt> 
<dd>Defines how the compat level was declared. This is null (for the same reason as <b>declared-compat-level</b>) or one of:</dd>
</dl> <dl> 
<dt>debian/compat</dt> 
<dd>The compatibility level was declared in the single line <i>debian/compat</i> file.</dd> 
<dt>X-DH-Compat: &lt;C&gt;</dt> 
<dd>The compatibility was declared in the <i>debian/control</i> via a the <b>X-DH-Compat</b> field. In the output, the <b>C</b> is replaced by the actual compatibility level. A full example value would be:  <pre>   X-DH-Compat: 15
    </pre> </dd> 
<dt>Build-Depends: debhelper-compat (= &lt;C&gt;)</dt> 
<dd>The compatibility was declared in the <i>debian/control</i> via a build dependency on the <b>debhelper-compat (= &lt;C&gt;)</b> package in the <b>Build-Depends</b> field. In the output, the <b>C</b> is replaced by the actual compatibility level. A full example value would be:  <pre>   Build-Depends: debhelper-compat (= 15)
    </pre> </dd>
</dl>  <h3>supported-compat-levels (AJSON, CRFA)</h3>
<p><b>Synopsis</b>: <b>dh_assistant</b> <b>supported-compat-levels</b></p>
<p>Outputs information about which compat levels, this build of debhelper knows about.</p>
<p>This command accepts no options or arguments.</p> <h3>which-build-system (AJSON)</h3>
<p><b>Synopsis</b>: <b>dh_assistant</b> <b>which-build-system</b> [<i>build step</i>] [<i>build system options</i>]</p>
<p>Output information about which build system would be used for a particular build step. The build step must be one of <b>configure</b>, <b>build</b>, <b>test</b>, <b>install</b> or <b>clean</b> and must be the first argument after <b>which-build-system</b> when provided. If omitted, it defaults to <b>configure</b> as it is the most reliable step to use auto-detection on in a clean source directory. Note that build steps do not always agree when using auto-detection - particularly if the <b>configure</b> step has not been run.</p>
<p>Additionally, the <b>clean</b> step can also provide &quot;surprising&quot; results for builds that rely on a separate build directory. In such cases, debhelper will return the first build system that uses a separate build directory rather than the one build system that <b>configure</b> would detect. This is generally a cosmetic issue as both build systems are all basically a glorified <b>rm -fr builddir</b> and more precise detection is functionally irrelevant as far as debhelper is concerned.</p>
<p>The option accepts all debhelper build system arguments - i.e., options you can pass to all of the <b>dh_auto_*</b> commands plus (for the <b>install</b> step) the <b>--destdir</b> option. These options affect the output and auto-detection in various ways. Passing <b>-S</b> or <b>--buildsystem</b> overrides the auto-detection (as it does for <b>dh_auto_*</b>) but it still provides introspection into the chosen build system.</p>
<p>Things that are useful to know about the output:</p>
<ul> <li>The key <b>build-system</b> is the build system that would be used by debhelper for the given step (with the given options, debhelper compat level, environment variables and the given working directory). When <b>-S</b> and <b>--buildsystem</b> are omitted, this is the result of debhelper's auto-detection logic. <p>The value is valid as a parameter for the <b>--buildsystem</b> option.</p> <p>The special value <b>&quot;none&quot;</b> is used to denote that no build system would be used (that is, a JSON <i>string</i>). This value is not present in <b>--list</b> parameter for the <b>dh_auto_*</b> commands, but since debhelper/12.9 the value is accepted for the <b>--buildsystem</b> option.</p> <p>Note that auto-detection is subject to limitations in regards to third-party build systems. While debhelper <i>does</i> support auto-detecting some third-party build systems, they must be installed for the detection to work. If they are not installed, the detection logic silently skips that build system (often resulting in <b>build-system</b> being <b>&quot;none&quot;</b> in the output).</p> </li> <li>The <b>build-directory</b> and <b>buildpath</b> values serve different but related purposes. The <b>build-directory</b> generally mirrors the <b>--builddirectory</b> option where as <b>buildpath</b> is the output directory that debhelper will use. Therefore the former will often be null when <b>--builddirectory</b> has not been passed while the latter will generally not be null (except when <b>build-system</b> is <b>none</b>).</li> <li>The <b>dest-directory</b> (<b>--destdir</b>) is undefined for all build steps except the <b>install</b> build step (will be output as null or absent). For the same reason, <b>--destdir</b> should only be passed for <b>install</b> build step. <p>Note that if not specified, this value is currently null by default.</p> </li> <li>The <b>parallel</b> value is subject to <b>DEB_BUILD_OPTIONS</b>. Notably, if that does not include the <b>parallel</b> keyword, then <b>parallel</b> field in the output will always be 1.</li> <li>Most fields in the output <i>can</i> be null. Particular if there is no build system is detected (or when <b>--buildsystem=none</b>). Additionally, many of the fields can be null even if there is a build system if the build system does not use/set/define that variable.</li>
</ul> <h3>parse-dh-cli-args (AJSON, BLD)</h3>
<p><b>Synopsis</b>: <b>dh_assistant</b> <b>parse-dh-cli-args</b> <i>dh_assistant-options</i> -- <i>command-line-options</i></p>
<p>Parses <i>command-line-options</i> like a <b>dh_*</b> command would and output a JSON document with the result.</p>
<p>This subcommand is aimed at supporting third-party commands in implementing the <b>debhelper</b> command-line parsing logic. The rules look deceptively simple but turns out to be very complex, which means that tools not written using the <b>Debian::Debhelper::Dh_Lib</b> module will be at a massive disadvantage. As a consequence, consumers get a mixed result since some times behave differently to the same options than others.</p>
<p>This command reacts to option parsing like any built debhelper command and therefore accounts for <b>DH_OPTIONS</b> and other such environment variables. However, since <b>dh_assistant</b> has to parse the options without knowing all arguments, it might get command specific options wrong if the value looks like option. As an example, if <b>dh_assistant</b> sees <b>--foo -a</b>, it assumes <b>-a</b> is the debhelper <b>-a</b> and leaves <b>--foo</b> as unparsed. If <b>--foo</b> always takes a parameter in the caller, then this is the wrong behavior. This ambiguity can be avoided if <b>--foo=-a</b> is passed instead. This problem can also occur due to &quot;bundling&quot; such as <b>-fa</b> (which debhelper reads as the two independent options <b>-f -a</b>. This is for the caller to avoid.</p>
<p>If the command returns successfully, the output will be JSON describing the options (see description below for the details). Otherwise, there will be a human readable error on stderr for what went wrong. Note that stderr can also be used to emit warnings on a successful run.</p>
<p>The <i>command-line-options</i> should be the command line options the caller wish to have parsed on their behalf.</p>
<p><i>Options specific for </i><b><i>dh_assistant</i></b></p>
<p>The command accepts the following arguments in the place of <i>dh_assistant-options</i>:</p>
<dl> 
<dt><b>--on-behalf-of-cmd=</b><i>COMMAND</i> (<b>mandatory</b>)</dt> 
<dd>The name of the command calling.</dd> 
<dt><b>--masquerade</b>, <b>--no-masquerade</b> (<i>optional</i>)</dt> 
<dd>Whether <b>dh_assistant</b> should pretend to be the caller if it outputs any warnings or errors. <p>By default, it will use its own name but mention the calling command. When <b>--masquerade</b> is passed, only the calling commands name will be listed in the log file. The difference being whether the user sees:</p>  <pre>  dh_assistant (for dh_command): ...
    </pre> <p>vs.</p>  <pre>  dh_command: ...
    </pre> <p>Though, this option is only relevant if the stderr of the <b>dh_assistant</b> process is not redirected away.</p> </dd> 
<dt><b>--inhibit-log</b>, <b>--no-inhibit-log</b> (<i>optional</i>)</dt> 
<dd>Whether <b>dh_assistant</b> should write to the debhelper log that the command has acted on the packages (when that is relevant). Any package name listed in <b>active-packages</b> of the output will be marked as acted on in the log when the log is used and <b>--inhibit-log</b> is used (which is the default). <p>This is necessary for <b>--remaining-packages</b> to work correctly in hook targets.</p> <p>If <b>--no-inhibit-log</b> is passed, the caller must update the log themselves on successful completion of the command.</p> </dd> 
<dt><b>--noop-warnings</b>, <b>--no-noop-warnings</b> (<i>optional</i>)</dt> 
<dd>It is possible for a command to end up in a situation where the command line options plus the current build implies there are no packages to be acted on. This results in the <b>active-packages</b> key of the output being an empty list. <p>Generally, the correct answer here is to output a warning and exit successfully despite having done nothing. By default (<b>--noop-warnings</b>), <b>dh_assistant</b> emits these warnings on behalf of the caller. The <b>--no-noop-warnings</b> can be used if the warning is undesirable for some reason.</p> </dd>
</dl>
<p><i>JSON output format</i></p>
<p>The output of this command is a JSON document of</p>

<pre>  {
    &quot;active-packages&quot;: [&quot;debhelper&quot;],
    &quot;debhelper-settings&quot;: {
      &quot;exclude&quot;: [],
      &quot;no-act&quot;: false,
      &quot;no-scripts&quot;: false,
      &quot;quiet&quot;: false,
      &quot;requested-staging-dir&quot;: null,
      &quot;verbose&quot;: false
    },
    &quot;options&quot;: {
      &quot;--all&quot;: false,
      &quot;--name&quot;: null,
      &quot;-d&quot;: null,
      &quot;-v&quot;: null,
      &quot;args&quot;: [],
      &quot;try-args&quot;: []
    },
    &quot;packages&quot;: {
      &quot;debhelper&quot;: {
         &quot;binary-arch&quot;: &quot;all&quot;,
         &quot;declared-arch&quot;: &quot;all&quot;,
         &quot;package-type&quot;: &quot;deb&quot;
      }
    }
  }
</pre>
<p>The keys have the following definition:</p>
<dl> 
<dt><b>active-packages</b></dt> 
<dd>List of packages to act on. <p>This list <i>can</i> be empty if the user requested packages that cannot be built. This can occur with <b>-a</b> when all packages are <b>Architecture: all</b> as an example.</p> <p>The value is always included and never null.</p> </dd> 
<dt><b>debhelper-settings</b></dt> 
<dd>This is an object of common and well defined debhelper options that might be of interest. Not all of these have a 1:1 with a command line option (<b>quiet</b> is a consequence of no <b>-v</b> combined with <b>DEB_BUILD_OPTIONS=terse</b>), but they are still provided here for simplicity. <p>The object is always included and never null.</p> <p>The following key-value pairs are defined in this object:</p> </dd>
</dl> <dl> 
<dt><b>verbose</b>, <b>quiet</b></dt> 
<dd>The <b>verbose</b> and <b>quiet</b> values define how verbose the command should be. They are never both true at the same time as debhelper prefers <b>-v</b> (verbose) over <b>terse</b> (quiet). However, they can both be <b>false</b> at the same time and this is the default state. <p>The <b>verbose</b> option is triggered by options like <b>-v</b>, <b>--verbose</b> or the <b>DH_VERBOSE</b> environment variable. The <b>quiet</b> option is triggered things like <b>DEB_BUILD_OPTIONS</b> containing <b>terse</b>.</p> <p>The values are always set, boolean and never null.</p> </dd> 
<dt><b>no-act</b></dt> 
<dd>When true, the user passed the <b>--no-act</b> option. The command is expected to write what it would do but not actually do it. The accuracy is on a best-effort basis, since actions can have side-effects that affect later actions and those can be difficult to emulate. <p>The value is always set, boolean and never null.</p> </dd> 
<dt><b>no-scripts</b></dt> 
<dd>These options correspond to the <b>--no-scripts</b> option. <p>They typically control whether the command should generate maintscripts. When true, the command should skip generation of such script snippets.</p> <p>Some command also use this to control whether triggers are generated for historical reasons.</p> <p>The value is always set, boolean and never null.</p> </dd> 
<dt><b>exclude</b></dt> 
<dd>This is a list of all the requested exclusions. Typically from <b>--exclude</b> options. However, it also includes values from other sources such as ENV variables. <p>It is up to the command to define how exclusions affect them if at all or even how they match. Common examples include substring matching or regexes on filenames.</p> <p>The value is always set, a list and never null, but the list can be empty.</p> </dd> 
<dt><b>requested-staging-dir</b></dt> 
<dd>This is a nullable string matching the <b>-P</b> option. If null (the default), then the default per package staging directory should be used (<i>debian/PACKAGE</i>). <p>It only makes sense when there is at most one active package. Note it can appear with no active packages if the command is called unconditionally with <b>-p PKG</b> and the provided package should not be built for some reason.</p> <p>Note: The directory (when provided) can be either relative or absolute based on how the value for the option was defined. Additionally, the directory is not required to exist as tools are expected to create directories as necessary.</p> </dd>
</dl> 
<dl> 
<dt><b>options</b></dt> 
<dd>This is an object containing information about command options used. <p>The object is always present and never null.</p> <p>The following key-value pairs are defined in this object:</p> </dd>
</dl> <dl> 
<dt><b>--all</b></dt> 
<dd>Whether the <b>--all</b> option was passed. It is a boolean option (never null). <p>This is a niche option and many commands ignore it.</p> </dd> 
<dt><b>--name</b></dt> 
<dd>If not null, the <b>--name</b> parameter was passed. For commands that support named configuration files, it defines the <i>named</i> segment of the files and typically also part of the basename the file is installed under (if installed). <p>Many commands ignore this option.</p> </dd> 
<dt><b>-d</b>, <b>-V</b></dt> 
<dd>These options are defined as common arguments but with no well-defined meaning. Commands are free to choose their own definition. <p>The <b>-d</b> is a boolean option (never null). The value is true if <b>-d</b> was passed and false otherwise. The <b>-V</b> is an parameter that optionally takes a string. It will be null, if <b>-V</b> is not passed otherwise it will be a string. The empty string means no value was passed to <b>-V</b>.</p> </dd> 
<dt><b>args</b></dt> 
<dd>List of arguments that <b>dh_assistant</b> did not understand and assume are arguments for the caller. Their relative order is preserved but debhelper specific options are removed. As an example, if <b>dh_assistant</b> is passed <b>--foo -a -v bar</b>, then <b>args</b> will be the list <b>[&quot;--foo&quot;, &quot;bar&quot;]</b>. <p>The value is always present, a list and never null. It can be and often is empty.</p> </dd> 
<dt><b>try-args</b></dt> 
<dd>List of arguments that were prefixed with <b>-O</b> and that <b>dh_assistant</b> did not understand. <p>The caller should try to parse each of them individually and accept the ones it understands. Unknown arguments should be ignored silently.</p> <p>When parameters that accept values are passed via <b>-O</b> they must always be passed with their value as a single argument (such as <b>-O--foo=bar</b>). This is a deeply root assumption in debhelper and caller is expected to follow that assumption rather than conditionally parsing an extra argument.</p> <p>The value is always present, a list and never null. It can be and often is empty.</p> </dd>
</dl> 
<dl> 
<dt><b>packages</b></dt> 
<dd>This is an object containing information about packages. <p>The object is always present and never null.</p> <p>Each key is the name of a package defined in <i>debian/control</i>. The values are an object. There is always a key for every package defined in <i>debian/control</i> even if they are not listed in <b>active-packages</b>.</p> <p>The following key-value pairs are defined in the per package object object:</p> </dd>
</dl> <dl> 
<dt><b>declared-arch</b></dt> 
<dd>This is the value of the <b>Architecture</b> field and therefore a string. That string can be interpreted as a space separated list of architectures or architecture wild cards. <p>If the value is equal to <b>all</b>, then the package is an &quot;arch:all&quot; package.</p> </dd> 
<dt><b>binary-arch</b></dt> 
<dd>This is the architecture of this binary package if it is built. Unlike <b>declared-arch</b> this is always a single architecture. <p>If the value is equal to <b>all</b>, then the package is an &quot;arch:all&quot; package.</p> <p>One can be forgiving for assuming this value is always either <b>all</b> or the value of <b>DEB_HOST_ARCH</b>. While that holds in 99.9% of the cases, debhelper supports some very special cases where that is not true. Consumers are recommended to use this value rather than doing their own computation here.</p> </dd> 
<dt><b>package-type</b></dt> 
<dd>This is the type of package being built (the <b>Package-Type</b> field). <p>Most commonly the value will be <b>deb</b>. However, <b>udeb</b> is another known value.</p> </dd>
</dl>  <h3>detect-hook-targets (EXEC, AJSON)</h3>
<p><b>Synopsis</b>: <b>dh_assistant</b> <b>detect-hook-targets</b></p>
<p>Detects possible override targets and hook targets that <b><a href="/docs/linux/man/1-dh/">dh</a></b>(1) might use (provided that the relevant command is in the sequence).</p>
<p>**UNSAFE**: This command relies on the output of make. Even it its dry-run mode, <b>make</b> may execute commands from <i>debian/rules</i>. Avoid using on packages from untrusted sources, where you have not reviewed the packaging for backdoors.</p>
<p>The detection is based on scanning the rules file for any target that <i>might look</i> like a hook target and can therefore list targets that are in fact not hook targets (or are but will never be triggered for other reasons).</p>
<p>The detection uses a similar logic for scanning the rules file and is therefore subject to makefile conditionals (i.e., the truth value of makefile conditionals can change whether a hook target is visible in the output of this command). In theory, you would have to setup up the environment to look like it would during a build for getting the most accurate output. Though, a lot of packages will not have conditional hook targets, so the &quot;out of the box&quot; behaviour will work well in most cases.</p>
<p>The output looks something like this:</p>

<pre>    {
       &quot;commands-not-in-path&quot;: [
          &quot;dh_foo&quot;
       ],
       &quot;hook-targets&quot;: [
          {
             &quot;command&quot;: &quot;dh_strip_nondeterminism&quot;,
             &quot;is-empty&quot;: true,
             &quot;package-section-param&quot;: null,
             &quot;filename&quot;: &quot;debian/rules&quot;,
             &quot;target-name&quot;: &quot;override_dh_strip_nondeterminism&quot;
          },
          {
             &quot;command&quot;: &quot;dh_foo&quot;,
             &quot;is-empty&quot;: false,
             &quot;package-section-param&quot;: &quot;-a&quot;,
             &quot;filename&quot;: &quot;debian/rules&quot;,
             &quot;target-name&quot;: &quot;override_dh_foo-arch&quot;
          }
       ]
    }
</pre>
<p>In more details:</p>
<dl> 
<dt>commands-not-in-path</dt> 
<dd>This attribute lists all the commands related to hook targets, which <b>dh_assistant</b> could <b>not</b> find in PATH. These are usually caused by either the command not being installed on the system where <b>dh_assistant</b> is run or by the command not existing at all. <p>If you are using this command to verify an hook target is present, please double check that the command is spelled correctly.</p> </dd> 
<dt>hook-targets</dt> 
<dd>List over hook targets found along with additional information about them.</dd>
</dl> <dl> 
<dt>command</dt> 
<dd>Attribute that lists which command this hook target is related too.</dd> 
<dt>target-name</dt> 
<dd>The actual target name detected in the <i>debian/rules</i> file.</dd> 
<dt>is-empty</dt> 
<dd>A boolean that determines whether <b><a href="/docs/linux/man/1-dh/">dh</a></b>(1) will optimize the hook out at runtime (see &quot;Completely empty targets&quot; in <b><a href="/docs/linux/man/1-dh/">dh</a></b>(1)). Note that empty override targets will still cause <b><a href="/docs/linux/man/1-dh/">dh</a></b>(1) to skip the original command.</dd> 
<dt>package-section-param</dt> 
<dd>This attribute defines what package selection parameter should be passed to <b>dh_*</b> commands used in the hook target. It can either be <b>-a</b>, <b>-i</b> or (if no parameter should be used) &quot;null&quot;.</dd> 
<dt>filename</dt> 
<dd>This attribute reports which file the target was found it. In most cases, this will always be &quot;debian/rules&quot; though in case of include files, the target could appear in an include file. Note this attribute is not super reliable as <b><a href="/docs/linux/man/1-make/">make</a></b>(1) only reports it for targets with a &quot;recipe&quot; (targets with commands inside them). When <b>make</b> does not provide the filename, <b>dh_assistant</b> blindly assumes the filename is &quot;debian/rules&quot; (as overrides via includes is not a commonly used feature). <p>Note this accuracy of this attribute is limited about what data <b>dh_assistant</b> can read out from the following command:</p>  <pre>    LC_ALL=C make -Rrnpsf debian/rules debhelper-fail-me 2&gt;/dev/null
    </pre> </dd>
</dl> 
<p>This command accepts no options or arguments.</p> <h3>detect-unknown-hook-targets (EXEC, AJSON, LINT)</h3>
<p><b>Synopsis</b>: <b>dh_assistant</b> <b>detect-unknown-hook-targets</b> [--output-format=json] [command-options]</p>
<p>Detects unknown and possibly misspelled override targets and hook targets in <i>debian/rules</i> that will most likely not be used by <b><a href="/docs/linux/man/1-dh/">dh</a></b>(1).</p>
<p>**UNSAFE**: This command relies on the output of make. Even it its dry-run mode, <b>make</b> may execute commands from <i>debian/rules</i>. Avoid using on packages from untrusted sources, where you have not reviewed the packaging for backdoors.</p>
<p>This command differs from <b>detect-hook-targets</b> subtly in the scope. The <b>detect-hook-targets</b> will list all targets that looks like hook targets whether they are applicable or not. This command show all hook targets, for which a command cannot be found in any sequence. Accordingly, this command is better for linting purposes whereas <b>detect-hook-targets</b> is better if you want to know which hook targets are present. All the limitations listed in <b>detect-hook-targets</b> about scanning the rules file apply equally to this command.</p>
<p>This command will attempt will attempt to load any sequence add-on listed via build-dependencies and therefore these must be installed. Additional modules can be passed via <b>--with</b> like with <b><a href="/docs/linux/man/1-dh/">dh</a></b>(1) as needed.</p>
<p>This command will also need one of the following perl modules to be available: Text::Levenshtein, Text::LevenshteinXS, Text::Levenshtein::XS. The first one can be installed via <b>apt install libtext-levenshtein-perl</b>.</p>
<p>The text output is intended for human consumption and should be self-explanatory. Since it is not stable, it will not be documented. The JSON output looks something like this:</p>

<pre>    {
       &quot;unknown-hook-targets&quot;: [
          {
             &quot;target-name&quot;: &quot;execute_before_dh_instlal&quot;,
             &quot;filename&quot;: &quot;debian/rules&quot;,
             &quot;candidates&quot;: [
                &quot;execute_before_dh_install&quot;
             ]
          }
       ],
      &quot;hook-targets-for-disabled-commands&quot;: [
          {
             &quot;filename&quot;: &quot;debian/rules&quot;,
             &quot;target-name&quot;: &quot;override_dh_builddeb&quot;,
             &quot;removed-by&quot;: &quot;zz-debputy&quot;
          }
       ],
    }
</pre>
<p>In more details:</p>
<dl> 
<dt>unknown-hook-targets</dt> 
<dd>List of all the unknown hook targets found along with additional information about them.</dd>
</dl> <dl> 
<dt>target-name</dt> 
<dd>The actual target name detected in the file (usually <i>debian/rules</i>).</dd> 
<dt>filename</dt> 
<dd>This attribute reports which file the target was found it. In most cases, this will always be &quot;debian/rules&quot; though in case of include files, the target could appear in an include file. Note this attribute is not super reliable as <b><a href="/docs/linux/man/1-make/">make</a></b>(1) only reports it for targets with a &quot;recipe&quot; (targets with commands inside them). When <b>make</b> does not provide the filename, <b>dh_assistant</b> blindly assumes the filename is &quot;debian/rules&quot; (as overrides via includes is not a commonly used feature). <p>Note this accuracy of this attribute is limited about what data <b>dh_assistant</b> can read out from the following command:</p>  <pre>    LC_ALL=C make -Rrnpsf debian/rules debhelper-fail-me 2&gt;/dev/null
    </pre> </dd> 
<dt>candidates</dt> 
<dd>When not null and not empty, each element in this list are names for likely candidates for the &quot;correct&quot; name of this target.</dd>
</dl> 
<dl> 
<dt>hook-targets-for-disabled-commands</dt> 
<dd>List of known hook targets found related to disabled commands along with additional information about them.</dd>
</dl> <dl> 
<dt>target-name</dt> 
<dd>The actual target name detected in the file (usually <i>debian/rules</i>).</dd> 
<dt>filename</dt> 
<dd>This attribute reports which file the target was found it. In most cases, this will always be &quot;debian/rules&quot; though in case of include files, the target could appear in an include file. Note this attribute is not super reliable as <b><a href="/docs/linux/man/1-make/">make</a></b>(1) only reports it for targets with a &quot;recipe&quot; (targets with commands inside them). When <b>make</b> does not provide the filename, <b>dh_assistant</b> blindly assumes the filename is &quot;debian/rules&quot; (as overrides via includes is not a commonly used feature). <p>Note this accuracy of this attribute is limited about what data <b>dh_assistant</b> can read out from the following command:</p>  <pre>    LC_ALL=C make -Rrnpsf debian/rules debhelper-fail-me 2&gt;/dev/null
    </pre> </dd> 
<dt>removed-by</dt> 
<dd>If present, this denotes the <b>dh</b> add-on that removed the command from the sequence (thereby disabling this command for that package). <p>Note this field is not present in all cases. As an example, as obsolete commands (such as <b>dh_gconf</b>) are not part of any sequence by the time they are marked as obsolete.</p> <p>If you (as a consumer) need to know whether a command is obsolete or the particular reason why a command was disabled, please file a feature request to get that data. The absence of <b>removed-by</b> is not guaranteed to imply the command is obsolete.</p> </dd>
</dl> 
<dl> 
<dt>issues</dt> 
<dd>If present, then it is a list of one or more reasons why this output is definitely incomplete. Each element in the list is an object with the following keys:</dd>
</dl> <dl> 
<dt>issue</dt> 
<dd>A key defining the issue. Currently, it is always <b>load-addon</b>, which signals that <b>dh_assistant</b> could not load the add-on listed in the <b>addon</b> key. <p>Parsers should assume new issue types may appear in the future.</p> </dd> 
<dt>addon</dt> 
<dd>If present, it defines the name of a <b>dh</b> sequence add-on that is related to the failure.</dd>
</dl> 
<p>This command accepts the following options:</p>
<dl> 
<dt><b>--output-format=</b><i>FORMAT</i></dt> 
<dd>Request a certain type of output format. Valid values are <b>text</b> or <b>json</b>. <p>The text format is intended for human consumption and may change between versions without any regard for machine consumption. If you want to use this command for machine consumption, please use the JSON format.</p> </dd> 
<dt><b>--no-linter-exit-code</b>, <b>--linter-exit-code</b></dt> 
<dd>These options control whether the command should exit with the linter exit code (2) or not (0) when an unknown target is found. By default, it uses the linter exit code when an unknown target is found.</dd> 
<dt><b>--with</b> <i>addon</i>, <b>--without</b> <i>addon</i></dt> 
<dd>These options behave the same as the <b><a href="/docs/linux/man/1-dh/">dh</a></b>(1) options with the same name.</dd>
</dl> <h3>list-commands (RJSON)</h3>
<p><b>Synopsis</b>: <b>dh_assistant</b> <b>list-commands</b> [--output-format=json] [command-options]</p>
<p>Load all <b>dh</b> sequence add-ons and extract a full list of all commands that will be invoked across all sequences. The command makes no attempt to filter out commands that will not be run due to override targets or due to certain sequences not being run (by <b>dh</b> or at all).</p>
<p>As the command will attempt to load all plugins, they must be installed.</p>
<p>The text output is intended for human consumption and should be self-explanatory. Since it is not stable, it will not be documented. The JSON output looks something like this:</p>

<pre>    {
       &quot;commands&quot;: [
          {
             &quot;command&quot;: &quot;dh_auto_build&quot;
          },
          {
             &quot;command&quot;: &quot;dh_auto_clean&quot;
          },
          [... more commands listed here... ]
       ],
       &quot;removed-commands&quot;: [
           {
             &quot;command&quot;: &quot;dh_gconf&quot;
          },
       ]
       &quot;issues&quot;: [
            {
                &quot;issue&quot;: &quot;load-addon&quot;,
                &quot;addon&quot;: &quot;foo&quot;
            }
       ]
    }
</pre>
<dl> 
<dt>commands</dt> 
<dd>The top level key containing the list of all commands. Each element in the list are an object and can have the following keys:</dd>
</dl> <dl> 
<dt>command</dt> 
<dd>The name of the command. <p>While most commands are resolved via PATH, a sequence add-on could register a command via a full path (by passing the path search). If so, the command provided in this output will also use the full path.</p> </dd>
</dl> 
<dl> 
<dt>disabled-commands</dt> 
<dd>The top level key containing the list of all known commands that have been disabled. Each element in the list are an object and can have the following keys:</dd>
</dl> <dl> 
<dt>command</dt> 
<dd>The name of the command. <p>While most commands are resolved via PATH, a sequence add-on could register a command via a full path (by passing the path search). If so, the command provided in this output will also use the full path.</p> </dd> 
<dt>removed-by</dt> 
<dd>If present, this denotes the <b>dh</b> add-on that removed the command from the sequence (thereby disabling this command for that package). <p>Note this field is not present in all cases. As an example, as obsolete commands (such as <b>dh_gconf</b>) are not part of any sequence by the time they are marked as obsolete.</p> <p>If you (as a consumer) need to know whether a command is obsolete or the particular reason why a command was disabled, please file a feature request to get that data. The absence of <b>removed-by</b> is not guaranteed to imply the command is obsolete.</p> </dd>
</dl> 
<dl> 
<dt>issues</dt> 
<dd>If present, then it is a list of one or more reasons why this output is definitely incomplete. Each element in the list is an object with the following keys:</dd>
</dl> <dl> 
<dt>issue</dt> 
<dd>A key defining the issue. Currently, it is always <b>load-addon</b>, which signals that <b>dh_assistant</b> could not load the add-on listed in the <b>addon</b> key. <p>Parsers should assume new issue types may appear in the future.</p> </dd> 
<dt>addon</dt> 
<dd>If present, it defines the name of a <b>dh</b> sequence add-on that is related to the failure.</dd>
</dl> 
<p>This command accepts the following options:</p>
<dl> 
<dt><b>--output-format=</b><i>FORMAT</i></dt> 
<dd>Request a certain type of output format. Valid values are <b>text</b> or <b>json</b>. <p>The text format is intended for human consumption and may change between versions without any regard for machine consumption. If you want to use this command for machine consumption, please use the JSON format.</p> </dd> 
<dt><b>--with</b> <i>addon</i>, <b>--without</b> <i>addon</i></dt> 
<dd>These options behave the same as the <b><a href="/docs/linux/man/1-dh/">dh</a></b>(1) options with the same name.</dd>
</dl> <h3>list-guessed-dh-config-files (AJSON)</h3>
<p><b>Synopsis</b>: <b>dh_assistant</b> <b>list-guessed-dh-config-files</b> [command-options]</p>
<p>Load all <b>dh</b> sequence add-ons declaratively depended on, determine the full list of commands could be relevant for this source package and for each command used, then attempt to <i>guess</i> which &quot;config files&quot; these commands are interested in.</p>
<p>The command will include config files for commands that are not active with current add-ons, since the commands might be run manually from hook targets.</p>
<p>Note this command only guesses &quot;per command config files&quot;. Standard global config files such as <i>debian/control</i>, <i>debian/rules</i>, and <i>debian/compat</i> are not included in this output.</p>
<p>As the command name implies, the resulting output is not a full list (and will never be). The <b>dh_assistant</b> tool have to derive this from optional metadata that commands can choose to provide and <b>dh_assistant</b> has no means to validate that this metadata is up to date.</p>
<p>As the command will attempt to load all plugins referenced by the package, they must be installed.</p>
<p>The text output is intended for human consumption and should be self-explanatory. Since it is not stable, it will not be documented. The JSON output looks something like this:</p>

<pre>    {
       &quot;config-files&quot;: [
          {
             &quot;commands&quot;: [
                {
                   &quot;command&quot;: &quot;dh_autoreconf_clean&quot;
                   &quot;is-active&quot;: true
                }
             ],
             &quot;file-type&quot;: &quot;pkgfile&quot;,
             &quot;pkgfile&quot;: &quot;autoreconf.before&quot;
          },
          {
             &quot;commands&quot;: [
                {
                   &quot;command&quot;: &quot;dh_installgsettings&quot;
                   &quot;is-active&quot;: true
                }
             ],
             &quot;file-type&quot;: &quot;pkgfile&quot;,
             &quot;pkgfile&quot;: &quot;gsettings-override&quot;
          },
          # [ ... more entries here ...]
       ],
       &quot;issues&quot;: [
           {
                &quot;issue&quot;: &quot;load-addon&quot;,
                &quot;addon&quot;: &quot;foo&quot;
           }
       ]
    }
</pre>
<dl> 
<dt>config-files</dt> 
<dd>The top level key containing the list of all config-files. Each element in the list are an object and can have the following keys:</dd>
</dl> <dl> 
<dt>file-type</dt> 
<dd>The type of config file detected. At the time of writing, this will either be <b>pkgfile</b> or <b>path</b>. However, other values may appear in the future. <p>When it is <b>pkgfile</b>, then the config file is a <b>debhelper pkgfile</b> (named after the <b>pkgfile</b> sub in Debian::Debhelper::Dh_Lib that locates the file). The value denoted by the <b>pkgfile</b> key will be the <i>stem</i> of the <b>pkgfile</b> (the <i>install</i> in <b>debian/package. </b><b><i>install</i></b>).</p> </dd> 
<dt>pkgfile</dt> 
<dd>When <b>file-type</b> is <b>pkgfile</b>, this key defines the name stem of the <b>pkgfile</b>. An example, this will be <b>install</b> for <b><a href="/docs/linux/man/1-dh_install/">dh_install</a></b>(1)'s config file and <b>docs</b> for <b><a href="/docs/linux/man/1-dh_installdocs/">dh_installdocs</a></b>(1)'s config file. <p>When <b>file-type</b> is <b>not</b> <b>pkgfile</b>, then this key will be absent.</p> <p>Typically names for these files are:</p>  <pre>     debian/PKGFILE
     debian/PACKAGE.PKGFILE
    </pre> <p>However, there are more variants caused by <b>--name</b> plus architecture specific suffixes.</p> </dd> 
<dt>path</dt> 
<dd>When <b>file-type</b> is <b>path</b>, this key defines the static path of the configuration. An example, this will be <b>debian/clean</b> for <b><a href="/docs/linux/man/1-dh_clean/">dh_clean</a></b>(1)'s config file and <b>debian/not-installed</b> for <b><a href="/docs/linux/man/1-dh_missing/">dh_missing</a></b>(1). <p>When <b>file-type</b> is <b>not</b> <b>path</b>, then this key will be absent.</p> </dd> 
<dt>internal</dt> 
<dd>This key may exist and any value for it is not standardized. Use at own peril. <p>It used for document certain specific implementation details such as bug compatibility and may change as the situation changes.</p> </dd> 
<dt>commands</dt> 
<dd>This key will be a list with each element in it being an object with the following keys:</dd>
</dl> <dl> 
<dt>command</dt> 
<dd>Name of the command that is interested in this config file. Multiple commands can be interested in the same config file. An example of this would be <b>dh_installinit</b>, <b>dh_installsystemd</b> and <b>dh_installtmpfiles</b>, which all reacts to (the now) deprecated <b>tmpfile</b> pkgfile. In the particular case, only one command reacts to the file for a given compat level (but that information is not available to <b>dh_assistant</b> and therefore is not available in this output either).</dd> 
<dt>is-active</dt> 
<dd>A boolean that determines whether the command is active with the loaded sequences. When false, the command is known to debhelper, but it is not run automatically via <b>dh</b>. The command might be explicitly removed by a sequence, marked as obsolete or possibly known to debhelper a command that would activate in a different command level (than the one currently active). <p>Note that commands that are not &quot;active&quot; can often still be invoked manually from <i>debian/rules</i> via hook targets. Therefore, this reflects whether <b>dh</b> would call the command directly or provide its standard hook targets for the command.</p> </dd> 
<dt>removed-by</dt> 
<dd>If present, this denotes the <b>dh</b> add-on that removed the command from the sequence (thereby disabling this command for that package). <p>Note this field is not present in all cases regardless of the value of <b>is-active</b>. As an example, as obsolete commands (such as <b>dh_gconf</b>) are not part of any sequence by the time they are marked as obsolete.</p> <p>If you (as a consumer) need to know whether a command is obsolete or the particular reason why a command was disabled, please file a feature request to get that data. The absence of <b>removed-by</b> plus <b>is-active</b> being false is not guaranteed to imply the command is obsolete.</p> </dd>
</dl>  
<dl> 
<dt>issues</dt> 
<dd>If present, then it is a list of one or more reasons why this output is definitely incomplete. Each element in the list is an object with the following keys:</dd>
</dl> <dl> 
<dt>issue</dt> 
<dd>A key defining the issue. Currently, it is always <b>load-addon</b>, which signals that <b>dh_assistant</b> could not load the add-on listed in the <b>addon</b> key. <p>Parsers should assume new issue types may appear in the future.</p> </dd> 
<dt>addon</dt> 
<dd>If present, it defines the name of a <b>dh</b> sequence add-on that is related to the failure.</dd>
</dl> 
<p>This command accepts the following options:</p>
<dl> 
<dt><b>--with</b> <i>addon</i>, <b>--without</b> <i>addon</i></dt> 
<dd>These options behave the same as the <b><a href="/docs/linux/man/1-dh/">dh</a></b>(1) options with the same name.</dd>
</dl> <h3>log-installed-files (BLD)</h3>
<p><b>Synopsis</b>: <b>dh_assistant</b> <b>log-installed-files</b> <b>-p</b><b><i>pkg</i></b> <i>[--on-behalf-of-cmd=dh_foo]</i> <b>path ...</b></p>
<p>Mark one or more paths as installed for a given package. This is useful for telling <b><a href="/docs/linux/man/1-dh_missing/">dh_missing</a></b>(1) that the paths have been installed manually.</p>
<p>The <b>--on-behalf-of-cmd</b> option can be used by third-party tools to have <b>dh_assistant</b> list them as the installer of the provided paths. The convention is to use the basename of the tool itself as its name (e.g. <b>dh_install</b>).</p>
<p>Please keep in mind that:</p>
<ul> <li><b>No</b> glob or substitution expansion is done by <b>dh_assistant</b> on the provided paths. If you want to use globs, have the shell perform the expansion first.</li> <li>Paths must be given as relative to the source root directory (e.g., <i>debian/tmp/...</i>)</li> <li>You <i>can</i> provide a directory. If you do, the directory and anything recursively below it will be considered as installed. Note that it is fine to provide the directory even if paths inside of it has been excluded as long as the directory is fully &quot;covered&quot;.</li> <li>Do not worry about providing the same filename twice in different invocations to <b>dh_assistant</b> due to <b>-arch</b> / <b>-indep</b> overrides. While it will be recorded multiple internally, <b><a href="/docs/linux/man/1-dh_missing/">dh_missing</a></b>(1) will deduplicate when it parses the records.</li>
</ul>
<p>Note this command only <i>marks</i> paths as installed. It does not actually install them - the caller should ensure that the paths are in fact handled (or installed).</p> <h3>restore-file-on-clean (BLD)</h3>
<p><b>Synopsis</b>: <b>dh_assistant</b> <b>restore-file-on-clean</b> <b>FILE ...</b></p>
<p>This command will take a backup of listed files and tell <b><a href="/docs/linux/man/1-dh_clean/">dh_clean</a></b>(1) to restore them when it runs.</p>
<p>Note that generally you do not need to restore modified files on clean. Often you can get away with just removing them if they are regenerated anyway (which is the most common case for files being modified during builds). Use this command when something taints a file and the build does not cope with the file being removed.</p>
<p>The file is stored in <b>debian/.debhelper</b>. If you remove this directory manually without calling <b><a href="/docs/linux/man/1-dh_clean/">dh_clean</a></b>(1) then your <b>dh_assistant</b> provided backup is gone permanently and the restore will never occur. At this point, only a version control system or another backup can restore the files.</p>
<p>The command has the following limitations:</p>
<dl> 
<dt>No thread-safety - concurrency will corrupt the restore</dt> 
<dd>The command relies on updating an internal index and concurrent writes will cause it to be corrupt. <p>While most <b>dh_*</b> commands does not use the underlying function, any of them could do so. Avoid running another <b>dh_*</b> command while <b>dh_assistant</b> processes this command (especially running multiple concurrent instances of <b>dh_assistant restore-file-on-clean</b> is asking for corruption!).</p> </dd> 
<dt>Files only, not directories nor symlinks to files</dt> 
<dd>This command will only restore files; not directories or symlinks to files. It will reject any non-files. <p>Additionally, if the directory containing the file is removed, the restore will fail (as <b>debhelper</b> does not track the directory, it cannot restore it reliably). If this happens, you can do a <b>mkdir</b> to restore the directory and run <b><a href="/docs/linux/man/1-dh_clean/">dh_clean</a></b>(1) again to get the files back. After that, consider what went wrong and whether you are using the correct tool(s).</p> </dd> 
<dt>Strict file names</dt> 
<dd>All filenames must be relative to the package root (without using the <b>./</b> prefix). No hidden files (that is any file starting with a period <b>.</b>) and no version control directories (such as <b>CVS</b>). The checks are best effort. <p>These checks are here to ensure you do not accidentally trash important data that would help you undo mistakes.</p> </dd> 
<dt>Heavy duty</dt> 
<dd>The command takes a <b>full copy</b> of all files you pass it. This is fine for a handful of small files, which is the intended use-case. If you find yourself passing 10+ files or very large files, you might be applying a sledgehammer where you needed a different tool.</dd>
</dl> <h3>compat-upgrade-checklist (EXEC)</h3>
<p><b>Synopsis</b>: <b>dh_assistant</b> <b>compat-upgrade-checklist</b> [<b>--target-compat</b> <i>N</i>]</p>
<p>This command generates a compat upgrade checklist for the current package.</p>
<p>The upgrade checklist is intended as an aid for contributors that upgrade a package to a newer compat level. Where possible, <b>dh_assistant</b> will attempt to detect whether some of the items are likely to be irrelevant and mark them as such. The logic will in many cases be a heuristic that can have false-positives and false-negatives.</p>
<p>The output is a markdown based checklist template aimed at being human-readable (output stability is not a goal). Typically, the user will want to direct standard output and then edit the checklist as they process to a file a la:</p>

<pre>    dh_assistant compat-upgrade-checklist &gt; debian/compat-upgrade-checklist.md
    editor debian/compat-upgrade-checklist.md
    # Iterate through the checklist, tweak the packaging, cross off items from the checklist (rinse and repeat)
    # Finally, remove the checklist.
    rm -f debian/compat-upgrade-checklist.md  # when the migration is complete
</pre>
<p>The command will provide a checklist up to latest stable compat level or the compat level provided via the <b>--target-compat</b> option.</p>
<p>This command accepts the following options:</p>
<dl> 
<dt><b>--target-compat</b> <i>N</i></dt> 
<dd>Request the upgrade checklist to stop at the provided compat level rather than the highest stable compat level. This option can be used to limit the checklist to a given compat level or request checklists for experimental compat levels. <p>The option <i>cannot</i> be used to generate a checklist for downgrading to a previous compat level. Trying to do so will result in an error message.</p> </dd>
</dl>
<p>Note: If you run this command from a git checkout of <b>debhelper</b>, the behavior is slight different, since it will not correctly track which compat levels are stable (it is a build-time inserted property). As such, you will see experimental compat levels in the checklists by default, and they will <b>not</b> be marked as such. If you use the git checkout, it falls on you to be extra careful with these limitations of the generated checklist.</p> <h3>supports (CFFA)</h3>
<p><b>Synopsis</b>: <b>dh_assistant</b> <b>supports</b> <b>COMMAND</b></p>
<p>This command is a scripting aid to programmatically determine whether <b>dh_assistant</b> knows about a given subcommand. Pass the name of a subcommand and this command will exit successfully if the subcommand was known and unsuccessfully otherwise.</p> <h2>COMMAND TAGS</h2>
<p>Most commands have one or more of the following &quot;tags&quot; associated with them. Their meaning is defined here.</p>
<dl> 
<dt>EXEC</dt> 
<dd>This command will or may execute content from the package. Do not run on untrusted packages. <p>Note: This tag only applies if the command will <i>out of the box</i> be unsafe. As an example, commands that parse the output of <b>make</b> is inherently unsafe, because it is trivial <b>make</b> to have <b>make</b> run code even in <b>--dry-run</b> mode. As a counter example, commands that only loads <b>dh</b> add-ons will be considered safe, because <b>PERL5LIB</b> is assumed to be curated to only include trusted plugins.</p> </dd> 
<dt>AJSON</dt> 
<dd>The command always provides JSON output. See &quot;JSON OUTPUT&quot; for details.</dd> 
<dt>RJSON</dt> 
<dd>The command *can* provide JSON output via <b>--output-format=json</b>, but does not do so by default. See &quot;JSON OUTPUT&quot; for details when using <b>--output-format=json</b>.</dd> 
<dt>LINT</dt> 
<dd>The command is or can be used for linting purposes. This command will exit with code 2 when an important issue is found. <b>Be careful</b> if the command is also tagged with <b>EXEC</b>. When this happens, the command should only be used on trusted content (see the <b>EXEC</b> tag for details). <p>Note that commands may have options that redefine what is considered an &quot;important&quot; issue.</p> </dd> 
<dt>CRFA</dt> 
<dd><i>Mnemonic &quot;Can be Run From Anywhere&quot;</i> <p>Most commands must be run inside a source package root directory (a directory containing <i>debian/control</i>) because debhelper will need the package metadata to lookup the information. Any command with this tag are exempt from this requirement and is expected to work regardless of where they are run.</p> </dd> 
<dt>BLD</dt> 
<dd>The command is intended to be used as a part of a package build. It may leave artifacts behind that will need a <b><a href="/docs/linux/man/1-dh_clean/">dh_clean</a></b>(1) invocation to remove.</dd>
</dl> <h2>JSON OUTPUT</h2>
<p>Most commands uses JSON format as output. Consumers need to be aware that:</p>
<ul> <li>Additional keys may be added at any time. For backwards compatibility, the absence of a key should in general be interpreted as null unless another default is documented or would be &quot;obvious&quot; for that case.</li> <li>Many keys can be null/undefined in special cases. As an example, some information may be unavailable when this command is run directly from the debhelper source (git repository).</li>
</ul>
<p>The output will be prettified when stdout is detected as a terminal. If you need to pipe the output to a pager/file (etc.) and still want it prettified, please use an external JSON formatter. An example of this:</p>

<pre>     dh_assistant supported-compat-levels | json_pp | less
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-debhelper/">debhelper</a></b>(7)</p>
<p>This program is a part of debhelper.</p>
