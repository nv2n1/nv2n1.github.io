---
title: "pherkin(1)"
name: "pherkin"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pherkin/"
description: "pherkin – Execute tests written using Test::BDD::Cucumber"
---

<p>pherkin – Execute tests written using Test::BDD::Cucumber</p> <h2>VERSION</h2>
<p>version 0.87</p> <h2>SYNOPSIS</h2>
<pre><code> pherkin
 pherkin some/path/features/</code></pre><h2>DESCRIPTION</h2>
<p>&quot;pherkin&quot; accepts a single argument of a directory name, defaulting to &quot;./features/&quot; if none is specified. This directory is searched for feature files (any file matching &quot;*.feature&quot;) and step definition files (any file matching &quot;*_steps.pl&quot;). The step definitions are loaded, and then the features executed.</p>
<p>Steps that pass are printed in green, those that fail in red, and those for which there is no step definition - or that are skipped as the result of a previous failure - as yellow.</p>
<p>&quot;pherkin&quot; will exit with a non-zero status if (and only if) the overall result is considered to be failing.</p> <h2>OPTIONS</h2>
<p>Controlling @INC</p>

<pre> -l, --lib              Add 'lib' to @INC
 -b, --blib             Add 'blib/lib' and 'blib/arch' to @INC
 -I [dir]               Add given directory to @INC
</pre>
<p>Controlling Execution</p>

<pre> -m, --match            Only match steps in from features with available ones
     --matching [mode]  Step function multiple matches behaviour:
                        `first` (default) selects first match, `relaxed` warns
                        and runs first match or `strict` stops execution
     --strict           Requires steps to be defined; fails on undefined
                        and pending steps (steps forcing 'skip')
</pre>
<p>Output formatting</p>

<pre> -o, --output           Output harness. Defaults to 'TermColor'. See 'Outputs'
 -c, --theme            Theme for 'TermColor'. `light` or `dark` (default)
</pre>
<p>Extra Steps</p>

<pre>  -s, --steps [path]    Include an extra step file, or directory of step files
                        (as identified by *_steps.pl; multiple use accepted)
</pre>
<p>Tag specifications</p>

<pre> -t, --tags &lt;expr&gt;      Run scenarios for which the tags satisfy the
                        cucumber tag expression &lt;expr&gt;
</pre>
<p>Configuration profiles (see CONFIGURATION PROFILES below/`man pherkin`)</p>

<pre> -g, --config [path]    A YAML file containing configuration profiles
 -p, --profile [name]   Name of the profile to load from the above config file.
                        Defaults to `default`
 --debug-profile        Shows information about which profile was loaded and how
                        and then terminates
</pre>
<p>Extensions</p>

<pre> -e Extension::Module   Load an extension. You can place a string in brackets at
                        the end of the module name which will be eval'd and
                        passed to new() for the extension.
</pre>
<p>Help</p>

<pre> --version              Print the version number.
 -h, -?, --help         Print usage information.
 --i18n LANG            List keywords for a particular language.
                        '--i18n help' lists all languages available.
</pre> <h2>OUTPUTS</h2>
<p>&quot;pherkin&quot; can output using any of the &quot;Test::BDD::Cucumber::Harness&quot; output modules. TermColor is the default, but TAP is also a reasonable option:</p>

<pre>  pherkin -o TermColor some/path/feature   # The default
  pherkin -o TAP some/path/feature         # TAP text output (for e.g. prove)
</pre> <h2>CONFIGURATION PROFILES</h2>
<p>You can specify sets of command line options using a YAML configuration file with named profiles in it, and the &quot;-g, --config&quot; and &quot;-p, --profile&quot; command line options.</p>
<p>If you don't specify a config file, the following paths are searched (in order) for one:</p>

<pre> (contents of $ENV{'PHERKIN_CONFIG'})
 .pherkin.yaml
 ./config/pherkin.yaml
 ./.config/pherkin.yaml
 t/.pherkin.yaml
 ~/.pherkin.yaml
</pre>
<p>The contents of each profile is merged in as if you'd specified it on the command line. &quot;default&quot; is used if you didn't specify one. For example:</p>

<pre> default:
   steps:
     - foo/steps
     - ~/steps
   output: TermColor
   tags: @tag1 or @tag2
</pre>
<p>is equivalent to:</p>

<pre>  --steps foo/steps --steps ~/steps --output TermColor --tags '@tag1 or @tag2'
</pre>
<p>If you specify both command-line options, and options in a configuration file, then the command-line ones override single-value items, and are placed at the end of multi-item ones.</p>
<p>If you specify &quot;--debug-profile&quot; then information showing which profile is loaded and how is printed to STDOUT, and then `pherkin` terminates.</p> <h3>EXTENSION CONFIGURATION</h3>
<p>Extensions named in the &quot;extensions&quot; section of the configuration will be loaded with the configuration from the configuration file:</p>

<pre> default:
   includes:
      # include location where extensions reside on disk
      - t/lib
   extensions:
      # extension with configuration
      Test::CucumberPush:
          key1: value1
          key2: value2
      # extension without configuration
      Test::CucumberPop:
</pre>
<p>Notice that contrary to all other configuration parameters, the names of the extensions are not prefixed with a dash (i.e. '- t/lib' vs 'Test::CucumberPush').</p>
<p>The example above is the equivalent of</p>

<pre>  use Test::CucumberPush;
  use Test::CucumberPop;
  Test::CucumberPush-&gt;new({ 'key1' =&gt; 'value1', 'key2' =&gt; 'value2' });
  Test::CucumberPop-&gt;new();
</pre> <h2>AUTHOR</h2>
<p>Peter Sergeant &quot;pete@clueball.com&quot;</p> <h2>LICENSE</h2>
<p>Copyright 2012-2014, Peter Sergeant; Licensed under the same terms as Perl</p>
