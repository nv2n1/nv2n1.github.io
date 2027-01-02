---
title: "ExtUtils::ModuleMaker::Opts(3)"
name: "extutils-modulemaker-opts"
section: "3"
letter: "e"
url: "/docs/linux/man/3-extutils-modulemaker-opts/"
description: "ExtUtils::ModuleMaker::Opts – Process command-line options for modulemaker"
---

<p>ExtUtils::ModuleMaker::Opts – Process command-line options for modulemaker</p> <h2>SYNOPSIS</h2>
<pre><code>    use ExtUtils::ModuleMaker::Opts;
    $eumm_package = q{ExtUtils::ModuleMaker};
    $eumm_script  = q{modulemaker};
    $opt = ExtUtils::ModuleMaker::Opts-&gt;new(
        $eumm_package,
        $eumm_script,
    );
    $mod = ExtUtils::ModuleMaker::Interactive-&gt;new(
        $opt-&gt;get_standard_options()
    );</code></pre><h2>DESCRIPTION</h2>
<p>The methods in this package provide processing of command-line options for <i>modulemaker</i>, the command-line utility associated with Perl extension ExtUtils::ModuleMaker, and for similar utilities associated with Perl extensions which subclass ExtUtils::ModuleMaker.</p> <h2>METHODS</h2> <h3>&quot;new()&quot;</h3>
<pre>  Usage     : $opt = ExtUtils::ModuleMaker::Opts-&gt;new($package,$script) from
              inside a command-line utility such as modulemaker
  Purpose   : Creates an ExtUtils::ModuleMaker::Opts object
  Returns   : An ExtUtils::ModuleMaker::Opts object
  Argument  : Two arguments:
              1. String holding 'ExtUtils::ModuleMaker' or a package
              subclassed therefrom, e.g., 'ExtUtils::ModuleMaker::PBP'.
              2. String holding 'modulemaker' or the name of a command-line
                 utility similar to 'modulemaker' and found in the
                 'scripts/' directory of the distribution named in
                 argument 1
</pre> <h3>&quot;get_standard_options()&quot;</h3>
<pre>  Usage     : %standard_options = $opt-&gt;get_standard_options from
              inside a command-line utility such as modulemaker
  Purpose   : Provide arguments to ExtUtils::ModuleMaker::Interactive::new()
              or to the constructor of the 'Interactive' package of a
              distribution subclassing ExtUtils::ModuleMaker
  Returns   : A hash suitable for passing to
              ExtUtils::ModuleMaker::Interactive::new() or similar constructor
  Argument  : n/a
</pre> <h2>SEE ALSO</h2>
<p><i>ExtUtils::ModuleMaker</i>, <i>modulemaker</i>, <i>ExtUtils::ModuleMaker::Interactive</i>, <i>ExtUtils::ModuleMaker::PBP</i>, <i>mmkrpbp</i>.</p>
