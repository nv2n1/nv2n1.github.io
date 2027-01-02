---
title: "CLI::Simple::Constants(3)"
name: "cli-simple-constants"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cli-simple-constants/"
description: "CLI::Simple::Constants – Exportable constants for CLI::Simple-based applications"
---

<p>CLI::Simple::Constants – Exportable constants for CLI::Simple-based applications</p> <h2>SYNOPSIS</h2>
<pre><code>  use CLI::Simple::Constants qw(:booleans :chars :log-levels);
  return $SUCCESS if $flag;
  print $PADDING, "=&gt;", $SPACE, $EQUALS_SIGN, "\n" if $DEBUG;</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a collection of constants commonly needed when building command-line tools, especially those using &quot;CLI::Simple&quot;.</p>
<p>It includes:</p>
<ul> <li>Boolean values for use in control flow or shell-style success/failure</li> <li>Character constants for formatting and CLI-friendly output</li> <li>Predefined log level names for use with Log::Log4perl</li> <li>Export tags for grouping constants by intent</li>
</ul> <h2>EXPORT TAGS</h2>
<ul> <li>:booleans <p>Semantic truthy and shell-style constants:</p>  <pre>  $TRUE    =&gt; 1
  $FALSE   =&gt; 0
  $SUCCESS =&gt; 0   # shell success
  $FAILURE =&gt; 1   # shell failure
    </pre> </li> <li>:chars <p>Export commonly used single-character string constants:</p>  <pre>  $AMPERSAND          =&gt; '&amp;'
  $COLON              =&gt; ':'
  $COMMA              =&gt; ','
  $DOUBLE_COLON       =&gt; '::'
  $DASH               =&gt; '-'
  $DOT                =&gt; '.'
  $EMPTY              =&gt; ''
  $EQUALS_SIGN        =&gt; '='
  $OCTOTHORP          =&gt; '#'
  $PERIOD             =&gt; '.'
  $QUESTION_MARK      =&gt; '?'
  $SLASH              =&gt; '/'
  $SPACE              =&gt; ' '
  $TEMPLATE_DELIMITER =&gt; '@'
  $UNDERSCORE         =&gt; '_'
    </pre> <p>Note: $DOT and $PERIOD are synonyms provided for semantic clarity.</p> </li> <li>:strings <p>String constants used for formatting:</p>  <pre>  $PADDING =&gt; '    '   # 4 spaces, commonly used for indentation
    </pre> </li> <li>:log-levels <p>Provides a hash mapping symbolic log level names to Log::Log4perl constants:</p>  <pre>  %LOG_LEVELS =&gt; (
    debug =&gt; $DEBUG,
    trace =&gt; $TRACE,
    info  =&gt; $INFO,
    warn  =&gt; $WARN,
    error =&gt; $ERROR,
    fatal =&gt; $FATAL,
  )
    </pre> </li> <li>:all <p>Exports all constants from the above tags.</p> </li>
</ul> <h2>SEE ALSO</h2>
<p>Log::Log4perl, CLI::Simple</p> <h2>AUTHOR</h2>
<p>Rob Lauer - &lt;rlauer@treasurersbriefcase.com&gt;</p> <h2>LICENSE</h2>
<p>Same terms as Perl itself.</p>
