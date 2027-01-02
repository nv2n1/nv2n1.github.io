---
title: "Paranoid::Input(3)"
name: "paranoid-input"
section: "3"
letter: "p"
url: "/docs/linux/man/3-paranoid-input/"
description: "Paranoid::Input – Paranoid input functions"
---

<p>Paranoid::Input – Paranoid input functions</p> <h2>VERSION</h2>
<p>$Id: lib/Paranoid/Input.pm, 2.10 2022/03/08 00:01:04 acorliss Exp $</p> <h2>SYNOPSIS</h2>
<pre><code>  use Paranoid::Input;
  $rv = detaint($userInput, "login", $detainted);
  $rv = detaint(@userInput, "login", @detainted);
  $rv = detaint(%userInput, "login", %detainted);
  $rv = detaint($input, qr#\w+\s+\d+#s);
  $rv = detaint(@input, qr#\w+\s+\d+#s);
  $rv = detaint(%input, qr#\w+\s+\d+#s);
  $rv = stringMatch($input, @strings);
  $Paranoid::Input::regexes{'new_type"} = qr/\w\s+\d+/s;
  $rv = pchomp($lines);
  $rv = pchomp(@lines);
  $rv = pchomp(%dict);
  # Chomp $_
  $rv = pchomp();</code></pre><h2>DESCRIPTION</h2>
<p>This provides some generic functions for working with text-based input. The main benefirst of this module is a relatively simple way of validating and detainting formatted text and performing platform-agnostic chomps.</p> <h2>IMPORT LISTS</h2>
<p>This module exports the following symbols by default:</p>

<pre>    detaint stringMatch pchomp
</pre>
<p>The following specialized import lists also exist:</p>

<pre>    List        Members
    --------------------------------------------------------
    all         @defaults NEWLINE_REGEX
</pre> <h2>VARIABLES</h2> <h3>NEWLINE_REGEX</h3>
<p>This returns regular expression that matches against DOS, UNIX, and legacy Mac line terminators. This is the regular expression used internally by pchomp to perform platform-agnostic chomps.</p>
<p>This is only exported if explicity requested, or under an import target of <b>:all</b>.</p> <h2>SUBROUTINES/METHODS</h2> <h3>detaint</h3>
<pre>  $rv = detaint($userInput, &quot;login&quot;, $val);
</pre>
<p>This function populates the passed data object with the detainted input from the first argument. The second argument specifies the type of data in the first argument, and is used to validate the input before detainting. If you don't want to use one of the built-in regular expressions you can, instead, pass your own custom regular expression.</p>
<p>The third argument is optional, but if used, must match the first argument's data type. If it is omitted all detainted values are used to overwrite the contents of the first argument. If detaint fails for any reason <b>undef</b> is used instead.</p>
<p>If the first argument fails to match against these regular expressions the function will return 0. If the string passed is either undefined or a zero-length string it will also return 0. And finally, if you attempt to use an unknown (or unregistered) data type it will also return 0, and log an error message in <b>Paranoid::ERROR</b>.</p>
<p>The following regular expressions are known by name:</p>

<pre>    Name            Description
    =========================================================
    alphabetic      Alphabetic characters
    alphanumeric    Alphabetic/numeric characters
    alphawhite      Alphabetic/whitespace characters
    alnumwhite      Alphabetic/numeric/whitespace characters
    email           RFC 822 Email address format
    filename        Essentially no-metacharacters
    fileglob        Same as filename, but with glob meta-
                    character support
    hostname        Alphanumeric/hyphenated host names
    ipv4addr        IPv4 address
    ipv4netaddr     IPv4 network address (CIDR/dotted quad)
    ipv6addr        IPv6 address
    ipv6netaddr     IPv6 network address (CIDR)
    login           UNIX login format
    nometa          Everything but meta-characters
    number          Integer/float/signed/unsigned
    int             Integer/signed/unsigned
    uint            Integer/unsigned
    float           Float/signed/unsigned
    ufloat          Float/unsigned
    bin             binary
    octal           octal
    hex             hexadecimal
</pre> <h3>stringMatch</h3>
<pre>  $rv = stringMatch($input, @strings);
</pre>
<p>This function does a multiline case insensitive regex match against the input for every string passed for matching. This does safe quoted matches (\Q$string\E) for all the strings, unless the string is a perl Regexp (defined with qr//) or begins and ends with /.</p>
<p><b>NOTE</b>: this performs a study in hopes that for a large number of regexes will be performed faster. This may not always be the case.</p> <h3>pchomp</h3>
<pre>    $rv = pchomp(@lines);
</pre>
<p><b>pchomp</b> is meant to be a drop-in replacement for chomp, primarily where you want it to work as a platform-agnostic line chomper. If <i>$/</i> is altered in any manner (slurp mode, fixed record length, etc.) it will assume that's not important and automatically call <b>chomp</b> instead. It should, then, be safe to be called in all instances in which you'd call <b>chomp</b> itself.</p>
<p>In a nutshell, this function attempts to avoid the assumption that <b>chomp</b> makes in that the latter assumes that all input it works upon was authored on the same system, using the same input record separators. Using <b>pchomp</b> in lieu of <b>chomp</b> will allow you to treat DOS, UNIX, and Mac-authored files identically with no additional coding.</p>
<p>Because it is assumed that <b>pchomp</b> will be used in potentially high frequency scenarios no <b>pdebug</b> calls are made within it to avoid exercising the stack any more than necessary. It is hoped that the relative simplicity of the subroutine should make debug use unnecessary.</p> <h2>DEPENDENCIES</h2>
<dl> 
<dt>o</dt> 
<dd>Carp</dd> 
<dt>o</dt> 
<dd>Paranoid</dd> 
<dt>o</dt> 
<dd>Paranoid::Debug</dd>
</dl>  <h2>AUTHOR</h2>
<p>Arthur Corliss (corliss@digitalmages.com)</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>This software is free software. Similar to Perl, you can redistribute it and/or modify it under the terms of either:</p>

<pre>  a)     the GNU General Public License
         &lt;https://www.gnu.org/licenses/gpl-1.0.html&gt; as published by the 
         Free Software Foundation &lt;http://www.fsf.org/&gt;; either version 1
         &lt;https://www.gnu.org/licenses/gpl-1.0.html&gt;, or any later version
         &lt;https://www.gnu.org/licenses/license-list.html#GNUGPL&gt;, or
  b)     the Artistic License 2.0
         &lt;https://opensource.org/licenses/Artistic-2.0&gt;,
</pre>
<p>subject to the following additional term: No trademark rights to &quot;Paranoid&quot; have been or are conveyed under any of the above licenses. However, &quot;Paranoid&quot; may be used fairly to describe this unmodified software, in good faith, but not as a trademark.</p>
<p>(c) 2005 - 2020, Arthur Corliss (corliss@digitalmages.com) (tm) 2008 - 2020, Paranoid Inc. (www.paranoid.com)</p>
