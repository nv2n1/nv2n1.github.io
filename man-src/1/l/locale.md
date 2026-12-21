---

title: "locale(1)"
name: "locale"
section: "1"
letter: "l"
url: "/docs/linux/man/1-locale/"
description: "locale – get locale-specific information"
---

<p>locale – get locale-specific information</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>locale</code></td> <td>[<i>option</i>]</td> </tr>
</table><table> <tr> <td><code>locale</code></td> <td>[<i>option</i>] <b>-a</b></td> </tr>
</table><table> <tr> <td><code>locale</code></td> <td>[<i>option</i>] <b>-m</b></td> </tr>
</table><table> <tr> <td><code>locale</code></td> <td>[<i>option</i>] <i>name</i> ...</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <b>locale</b> command displays information about the current locale, or all locales, on standard output.</p>
<p>When invoked without arguments, <b>locale</b> displays the current locale settings for each locale category (see <b><a href="/docs/linux/man/5-locale/">locale</a></b>(5)), based on the settings of the environment variables that control the locale (see <b><a href="/docs/linux/man/7-locale/">locale</a></b>(7)). Values for variables set in the environment are printed without double quotes, implied values are printed with double quotes.</p>
<p>If either the <b>-a</b> or the <b>-m</b> option (or one of their long-format equivalents) is specified, the behavior is as follows:</p>
<dl> 
<dt><b>--all-locales</b></dt> 
 
<dt><b>-a</b></dt> 
<dd>Display a list of all available locales. The <b>-v</b> option causes the <b>LC_IDENTIFICATION</b> metadata about each locale to be included in the output.</dd> 
<dt><b>--charmaps</b></dt> 
 
<dt><b>-m</b></dt> 
<dd>Display the available charmaps (character set description files). To display the current character set for the locale, use <i>locale -c charmap</i>.</dd>
</dl>
<p>The <b>locale</b> command can also be provided with one or more arguments, which are the names of locale keywords (for example, <i>date_fmt</i>, <i>ctype-class-names</i>, <i>yesexpr</i>, or <i>decimal_point</i>) or locale categories (for example, <b>LC_CTYPE</b> or <b>LC_TIME</b>). For each argument, the following is displayed:</p>
<dl> 
<dt>•</dt> 
<dd>For a locale keyword, the value of that keyword to be displayed.</dd> 
<dt>•</dt> 
<dd>For a locale category, the values of all keywords in that category are displayed.</dd>
</dl>
<p>When arguments are supplied, the following options are meaningful:</p>
<dl> 
<dt><b>--category-name</b></dt> 
 
<dt><b>-c</b></dt> 
<dd>For a category name argument, write the name of the locale category on a separate line preceding the list of keyword values for that category.</dd>
<dd>For a keyword name argument, write the name of the locale category for this keyword on a separate line preceding the keyword value.</dd> 
 
<dd>This option improves readability when multiple name arguments are specified. It can be combined with the <b>-k</b> option.</dd></dl>
<dl> 
<dt><b>--keyword-name</b></dt> 
 
<dt><b>-k</b></dt> 
<dd>For each keyword whose value is being displayed, include also the name of that keyword, so that the output has the format:</dd>
<dd><pre><i>keyword</i>=&quot;<i>value</i>&quot;
    </pre> </dd></dl>
<p>The <b>locale</b> command also knows about the following options:</p>
<dl> 
<dt><b>--verbose</b></dt> 
 
<dt><b>-v</b></dt> 
<dd>Display additional information for some command-line option and argument combinations.</dd> 
<dt><b>--help</b></dt> 
 
<dt><b>-?</b></dt> 
<dd>Display a summary of command-line options and arguments and exit.</dd> 
<dt><b>--usage</b></dt> 
<dd>Display a short usage message and exit.</dd> 
<dt><b>--version</b></dt> 
 
<dt><b>-V</b></dt> 
<dd>Display the program version and exit.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>/usr/lib/locale/locale-archive</i></dt> 
<dd>Usual default locale archive location.</dd> 
<dt><i>/usr/share/i18n/locales</i></dt> 
<dd>Usual default path for locale definition files.</dd>
</dl> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001.</p> <h2>EXAMPLES</h2>
<pre>$<b> locale</b>;
LANG=en_US.UTF-8
LC_CTYPE=&quot;en_US.UTF-8&quot;
LC_NUMERIC=&quot;en_US.UTF-8&quot;
LC_TIME=&quot;en_US.UTF-8&quot;
LC_COLLATE=&quot;en_US.UTF-8&quot;
LC_MONETARY=&quot;en_US.UTF-8&quot;
LC_MESSAGES=&quot;en_US.UTF-8&quot;
LC_PAPER=&quot;en_US.UTF-8&quot;
LC_NAME=&quot;en_US.UTF-8&quot;
LC_ADDRESS=&quot;en_US.UTF-8&quot;
LC_TELEPHONE=&quot;en_US.UTF-8&quot;
LC_MEASUREMENT=&quot;en_US.UTF-8&quot;
LC_IDENTIFICATION=&quot;en_US.UTF-8&quot;
LC_ALL=</pre>
<pre>$<b> locale date_fmt</b>;
%a %b %e %H:%M:%S %Z %Y</pre>
<pre>$<b> locale -k date_fmt</b>;
date_fmt=&quot;%a %b %e %H:%M:%S %Z %Y&quot;</pre>
<pre>$<b> locale -ck date_fmt</b>;
LC_TIME
date_fmt=&quot;%a %b %e %H:%M:%S %Z %Y&quot;</pre>
<pre>$<b> locale LC_TELEPHONE</b>;
+%c (%a) %l
(%a) %l
11
1
UTF-8</pre>
<pre>$<b> locale -k LC_TELEPHONE</b>;
tel_int_fmt=&quot;+%c (%a) %l&quot;
tel_dom_fmt=&quot;(%a) %l&quot;
int_select=&quot;11&quot;
int_prefix=&quot;1&quot;
telephone-codeset=&quot;UTF-8&quot;
</pre>
<p>The following example compiles a custom locale from the <i>./wrk</i> directory with the <b><a href="/docs/linux/man/1-localedef/">localedef</a></b>(1) utility under the <i>$HOME/.locale</i> directory, then tests the result with the <b><a href="/docs/linux/man/1-date/">date</a></b>(1) command, and then sets the environment variables <b>LOCPATH</b> and <b>LANG</b> in the shell profile file so that the custom locale will be used in the subsequent user sessions:</p>

<pre>$<b> mkdir -p $HOME/.locale</b>;
$<b> I18NPATH=./wrk/ localedef -f UTF-8 -i fi_SE $HOME/.locale/fi_SE.UTF-8</b>;
$<b> LOCPATH=$HOME/.locale LC_ALL=fi_SE.UTF-8 date</b>;
$<b> echo &quot;export LOCPATH=\$HOME/.locale&quot; &gt;&gt; $HOME/.bashrc</b>;
$<b> echo &quot;export LANG=fi_SE.UTF-8&quot; &gt;&gt; $HOME/.bashrc</b>;
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-localedef/">localedef</a></b>(1), <b><a href="/docs/linux/man/5-charmap/">charmap</a></b>(5), <b><a href="/docs/linux/man/5-locale/">locale</a></b>(5), <b><a href="/docs/linux/man/7-locale/">locale</a></b>(7)</p>
