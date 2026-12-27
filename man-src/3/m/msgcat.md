---
title: "msgcat(3)"
name: "msgcat"
section: "3"
letter: "m"
url: "/docs/linux/man/3-msgcat/"
description: "msgcat – Tcl message catalog"
---

<p>msgcat – Tcl message catalog</p> <h2>SYNOPSIS</h2>
<pre><code>package require Tcl 8.5
package require msgcat 1.6
::msgcat::mc src-string ?arg arg ...?
::msgcat::mcmax ?src-string src-string ...?
::msgcat::mcexists ?-exactnamespace? ?-exactlocale? src-string
::msgcat::mclocale ?newLocale?
::msgcat::mcpreferences
::msgcat::mcloadedlocales subcommand ?locale?
::msgcat::mcload dirname
::msgcat::mcset locale src-string ?translate-string?
::msgcat::mcmset locale src-trans-list
::msgcat::mcflset src-string ?translate-string?
::msgcat::mcflmset src-trans-list
::msgcat::mcunknown locale src-string ?arg arg ...?
::msgcat::mcpackagelocale subcommand ?locale?
::msgcat::mcpackageconfig subcommand option ?value?
::msgcat::mcforgetpackage</code></pre><h2>DESCRIPTION</h2>
<p>The <b>msgcat</b> package provides a set of functions that can be used to manage multi-lingual user interfaces. Text strings are defined in a “message catalog” which is independent from the application, and which can be edited or localized without modifying the application source code. New languages or locales may be provided by adding a new file to the message catalog.</p>
<p><b>msgcat</b> distinguishes packages by its namespace. Each package has its own message catalog and configuration settings in <b>msgcat</b>.</p>
<p>A <i>locale</i> is a specification string describing a user language like <b>de_ch</b> for Swiss German. In <b>msgcat</b>, there is a global locale initialized by the system locale of the current system. Each package may decide to use the global locale or to use a package specific locale.</p>
<p>The global locale may be changed on demand, for example by a user initiated language change or within a multi user application like a web server.</p> <h2>COMMANDS</h2>
<dl> 
<dt><b>::msgcat::mc </b><i>src-string</i> ?<i>arg arg ...</i>?</dt> 
<dd>Returns a translation of <i>src-string</i> according to the current locale. If additional arguments past <i>src-string</i> are given, the <b>format</b> command is used to substitute the additional arguments in the translation of <i>src-string</i>.</dd>
</dl> <p><b>::msgcat::mc</b> will search the messages defined in the current namespace for a translation of <i>src-string</i>; if none is found, it will search in the parent of the current namespace, and so on until it reaches the global namespace. If no translation string exists, <b>::msgcat::mcunknown</b> is called and the string returned from <b>::msgcat::mcunknown</b> is returned.</p>
<p><b>::msgcat::mc</b> is the main function used to localize an application. Instead of using an English string directly, an application can pass the English string through <b>::msgcat::mc</b> and use the result. If an application is written for a single language in this fashion, then it is easy to add support for additional languages later simply by defining new message catalog entries.</p> <dl> 
<dt><b>::msgcat::mcmax ?</b><i>src-string src-string ...</i>?</dt> 
<dd>Given several source strings, <b>::msgcat::mcmax</b> returns the length of the longest translated string. This is useful when designing localized GUIs, which may require that all buttons, for example, be a fixed width (which will be the width of the widest button).</dd> 
<dt><b>::msgcat::mcexists</b> ?<b>-exactnamespace</b>? ?<b>-exactlocale</b>? <i>src-string</i></dt> 
<dd>Return true, if there is a translation for the given <i>src-string</i>.</dd>
</dl>

<p>The search may be limited by the option <b>-exactnamespace</b> to only check the current namespace and not any parent namespaces.</p><p>It may also be limited by the option <b>-exactlocale</b> to only check the first prefered locale (e.g. first element returned by <b>::msgcat::mcpreferences</b> if global locale is used).</p> <dl> 
<dt><b>::msgcat::mclocale </b>?<i>newLocale</i>?</dt> 
<dd>This function sets the locale to <i>newLocale</i>. If <i>newLocale</i> is omitted, the current locale is returned, otherwise the current locale is set to <i>newLocale</i>. msgcat stores and compares the locale in a case-insensitive manner, and returns locales in lowercase. The initial locale is determined by the locale specified in the user's environment. See <b>LOCALE SPECIFICATION</b> below for a description of the locale string format.</dd>
</dl> <p>If the locale is set, the preference list of locales is evaluated. Locales in this list are loaded now, if not jet loaded.</p> <dl> 
<dt><b>::msgcat::mcpreferences</b></dt> 
<dd>Returns an ordered list of the locales preferred by the user, based on the user's language specification. The list is ordered from most specific to least preference. The list is derived from the current locale set in msgcat by <b>::msgcat::mclocale</b>, and cannot be set independently. For example, if the current locale is en_US_funky, then <b>::msgcat::mcpreferences</b> returns <b>{en_us_funky en_us en {}}</b>.</dd> 
<dt><b>::msgcat::mcloadedlocales subcommand</b> ?<i>locale</i>?</dt> 
<dd>This group of commands manage the list of loaded locales for packages not setting a package locale.</dd>
</dl>

<p>The subcommand <b>get</b> returns the list of currently loaded locales.</p><p>The subcommand <b>present</b> requires the argument <i>locale</i> and returns true, if this locale is loaded.</p>
<p>The subcommand <b>clear</b> removes all locales and their data, which are not in the current preference list.</p> <dl> 
<dt><b>::msgcat::mcload </b><i>dirname</i></dt> 
<dd>Searches the specified directory for files that match the language specifications returned by <b>::msgcat::mcloadedlocales get</b> (or <b>msgcat::mcpackagelocale preferences</b> if a package locale is set) (note that these are all lowercase), extended by the file extension “.msg”. Each matching file is read in order, assuming a UTF-8 encoding. The file contents are then evaluated as a Tcl script. This means that Unicode characters may be present in the message file either directly in their UTF-8 encoded form, or by use of the backslash-u quoting recognized by Tcl evaluation. The number of message files which matched the specification and were loaded is returned.</dd>
</dl> <p>In addition, the given folder is stored in the <b>msgcat</b> package configuration option <i>mcfolder</i> to eventually load message catalog files required by a locale change.</p> <dl> 
<dt><b>::msgcat::mcset </b><i>locale src-string </i>?<i>translate-string</i>?</dt> 
<dd>Sets the translation for <i>src-string</i> to <i>translate-string</i> in the specified <i>locale</i> and the current namespace. If <i>translate-string</i> is not specified, <i>src-string</i> is used for both. The function returns <i>translate-string</i>.</dd> 
<dt><b>::msgcat::mcmset </b><i>locale src-trans-list</i></dt> 
<dd>Sets the translation for multiple source strings in <i>src-trans-list</i> in the specified <i>locale</i> and the current namespace. <i>src-trans-list</i> must have an even number of elements and is in the form {<i>src-string translate-string</i> ?<i>src-string</i> <i>translate-string ...</i>?} <b>::msgcat::mcmset</b> can be significantly faster than multiple invocations of <b>::msgcat::mcset</b>. The function returns the number of translations set.</dd> 
<dt><b>::msgcat::mcflset </b><i>src-string </i>?<i>translate-string</i>?</dt> 
<dd>Sets the translation for <i>src-string</i> to <i>translate-string</i> in the current namespace for the locale implied by the name of the message catalog being loaded via <b>::msgcat::mcload</b>. If <i>translate-string</i> is not specified, <i>src-string</i> is used for both. The function returns <i>translate-string</i>.</dd> 
<dt><b>::msgcat::mcflmset </b><i>src-trans-list</i></dt> 
<dd>Sets the translation for multiple source strings in <i>src-trans-list</i> in the current namespace for the locale implied by the name of the message catalog being loaded via <b>::msgcat::mcload</b>. <i>src-trans-list</i> must have an even number of elements and is in the form {<i>src-string</i> <i>translate-string</i> ?<i>src-string translate-string ...</i>?} <b>::msgcat::mcflmset</b> can be significantly faster than multiple invocations of <b>::msgcat::mcflset</b>. The function returns the number of translations set.</dd> 
<dt><b>::msgcat::mcunknown </b><i>locale src-string</i> ?<i>arg arg ...</i>?</dt> 
<dd>This routine is called by <b>::msgcat::mc</b> in the case when a translation for <i>src-string</i> is not defined in the current locale. The default action is to return <i>src-string</i> passed by format if there are any arguments. This procedure can be redefined by the application, for example to log error messages for each unknown string. The <b>::msgcat::mcunknown</b> procedure is invoked at the same stack context as the call to <b>::msgcat::mc</b>. The return value of <b>::msgcat::mcunknown</b> is used as the return value for the call to <b>::msgcat::mc</b>.</dd>
</dl> <p>Note that this routine is only called if the concerned package did not set a package locale unknown command name.</p> <dl> 
<dt><b>::msgcat::mcforgetpackage</b></dt> 
<dd>The calling package clears all its state within the <b>msgcat</b> package including all settings and translations.</dd>
</dl> <h2>LOCALE SPECIFICATION</h2>
<p>The locale is specified to <b>msgcat</b> by a locale string passed to <b>::msgcat::mclocale</b>. The locale string consists of a language code, an optional country code, and an optional system-specific code, each separated by “_”. The country and language codes are specified in standards ISO-639 and ISO-3166. For example, the locale “en” specifies English and “en_US” specifies U.S. English.</p>
<p>When the msgcat package is first loaded, the locale is initialized according to the user's environment. The variables <b>env(LC_ALL)</b>, <b>env(LC_MESSAGES)</b>, and <b>env(LANG)</b> are examined in order. The first of them to have a non-empty value is used to determine the initial locale. The value is parsed according to the XPG4 pattern</p>
 <pre>language[_country][.codeset][@modifier]</pre> <p>to extract its parts. The initial locale is then set by calling <b>::msgcat::mclocale</b> with the argument</p>
 <pre>language[_country][_modifier]</pre> <p>On Windows and Cygwin, if none of those environment variables is set, msgcat will attempt to extract locale information from the registry. From Windows Vista on, the RFC4747 locale name &quot;lang-script-country-options&quot; is transformed to the locale as &quot;lang_country_script&quot; (Example: sr-Latn-CS -&gt; sr_cs_latin). For Windows XP, the language id is transformed analoguously (Example: 0c1a -&gt; sr_yu_cyrillic). If all these attempts to discover an initial locale from the user's environment fail, msgcat defaults to an initial locale of “C”.</p>
<p>When a locale is specified by the user, a “best match” search is performed during string translation. For example, if a user specifies en_GB_Funky, the locales “en_gb_funky”, “en_gb”, “en” and “” (the empty string) are searched in order until a matching translation string is found. If no translation string is available, then the unknown handler is called.</p> <h2>NAMESPACES AND MESSAGE CATALOGS</h2>
<p>Strings stored in the message catalog are stored relative to the namespace from which they were added. This allows multiple packages to use the same strings without fear of collisions with other packages. It also allows the source string to be shorter and less prone to typographical error.</p>
<p>For example, executing the code</p>
 <pre><b>::msgcat::mcset</b> en hello &quot;hello from ::&quot;
namespace eval foo {
    <b>::msgcat::mcset</b> en hello &quot;hello from ::foo&quot;
}
puts [<b>::msgcat::mc</b> hello]
namespace eval foo {puts [<b>::msgcat::mc</b> hello]}</pre> <p>will print</p>
 <pre>hello from ::
hello from ::foo</pre> <p>When searching for a translation of a message, the message catalog will search first the current namespace, then the parent of the current namespace, and so on until the global namespace is reached. This allows child namespaces to “inherit” messages from their parent namespace.</p>
<p>For example, executing (in the “en” locale) the code</p>
 <pre><b>::msgcat::mcset</b> en m1 &quot;:: message1&quot;
<b>::msgcat::mcset</b> en m2 &quot;:: message2&quot;
<b>::msgcat::mcset</b> en m3 &quot;:: message3&quot;
namespace eval ::foo {
    <b>::msgcat::mcset</b> en m2 &quot;::foo message2&quot;
    <b>::msgcat::mcset</b> en m3 &quot;::foo message3&quot;
}
namespace eval ::foo::bar {
    <b>::msgcat::mcset</b> en m3 &quot;::foo::bar message3&quot;
}
namespace import <b>::msgcat::mc</b>
puts &quot;[<b>mc</b> m1]; [<b>mc</b> m2]; [<b>mc</b> m3]&quot;
namespace eval ::foo {puts &quot;[<b>mc</b> m1]; [<b>mc</b> m2]; [<b>mc</b> m3]&quot;}
namespace eval ::foo::bar {puts &quot;[<b>mc</b> m1]; [<b>mc</b> m2]; [<b>mc</b> m3]&quot;}</pre> <p>will print</p>
 <pre>:: message1; :: message2; :: message3
:: message1; ::foo message2; ::foo message3
:: message1; ::foo message2; ::foo::bar message3</pre> <h2>LOCATION AND FORMAT OF MESSAGE FILES</h2>
<p>Message files can be located in any directory, subject to the following conditions:</p>
<dl> 
<dt>[1]</dt> 
<dd>All message files for a package are in the same directory.</dd> 
<dt>[2]</dt> 
<dd>The message file name is a msgcat locale specifier (all lowercase) followed by “.msg”. For example:</dd>
</dl>
 <pre>es.msg    — spanish
en_gb.msg — United Kingdom English</pre> <p><i>Exception:</i> The message file for the root locale “” is called “<b>ROOT.msg</b>”. This exception is made so as not to cause peculiar behavior, such as marking the message file as “hidden” on Unix file systems.</p>
<dl> 
<dt>[3]</dt> 
<dd>The file contains a series of calls to <b>mcflset</b> and <b>mcflmset</b>, setting the necessary translation strings for the language, likely enclosed in a <b>namespace eval</b> so that all source strings are tied to the namespace of the package. For example, a short <b>es.msg</b> might contain:</dd>
</dl>
 <pre>namespace eval ::mypackage {
    <b>::msgcat::mcflset</b> &quot;Free Beer&quot; &quot;Cerveza Gratis&quot;
}</pre> <h2>RECOMMENDED MESSAGE SETUP FOR PACKAGES</h2>
<p>If a package is installed into a subdirectory of the <b>tcl_pkgPath</b> and loaded via <b>package require</b>, the following procedure is recommended.</p>
<dl> 
<dt>[1]</dt> 
<dd>During package installation, create a subdirectory <b>msgs</b> under your package directory.</dd> 
<dt>[2]</dt> 
<dd>Copy your *.msg files into that directory.</dd> 
<dt>[3]</dt> 
<dd>Add the following command to your package initialization script:</dd>
</dl>
 <pre># load language files, stored in msgs subdirectory
<b>::msgcat::mcload</b> [file join [file dirname [info script]] msgs]</pre> <h2>POSITIONAL CODES FOR FORMAT AND SCAN COMMANDS</h2>
<p>It is possible that a message string used as an argument to <b>format</b> might have positionally dependent parameters that might need to be repositioned. For example, it might be syntactically desirable to rearrange the sentence structure while translating.</p>
 <pre>format &quot;We produced %d units in location %s&quot; $num $city
format &quot;In location %s we produced %d units&quot; $city $num</pre> <p>This can be handled by using the positional parameters:</p>
 <pre>format &quot;We produced %1\$d units in location %2\$s&quot; $num $city
format &quot;In location %2\$s we produced %1\$d units&quot; $num $city</pre> <p>Similarly, positional parameters can be used with <b>scan</b> to extract values from internationalized strings. Note that it is not necessary to pass the output of <b>::msgcat::mc</b> to <b>format</b> directly; by passing the values to substitute in as arguments, the formatting substitution is done directly.</p>
 <pre><b>msgcat::mc</b> {Produced %1$d at %2$s} $num $city
# ... where that key is mapped to one of the
# human-oriented versions by <b>msgcat::mcset</b></pre> <h2>PACKAGE PRIVATE LOCALE</h2>
<p>A package using <b>msgcat</b> may choose to use its own package private locale and its own set of loaded locales, independent to the global locale set by <b>::msgcat::mclocale</b>.</p>
<p>This allows a package to change its locale without causing any locales load or removal in other packages and not to invoke the global locale change callback (see below).</p>
<p>This action is controled by the following ensemble:</p>
<dl> 
<dt><b>::msgcat::mcpackagelocale set</b> ?<i>locale</i>?</dt> 
<dd>Set or change a package private locale. The package private locale is set to the given <i>locale</i> if the <i>locale</i> is given. If the option <i>locale</i> is not given, the package is set to package private locale mode, but no locale is changed (e.g. if the global locale was valid for the package before, it is copied to the package private locale).</dd>
</dl>

<p>This command may cause the load of locales.</p>
<dl> 
<dt><b>::msgcat::mcpackagelocale get</b></dt> 
<dd>Return the package private locale or the global locale, if no package private locale is set.</dd> 
<dt><b>::msgcat::mcpackagelocale preferences</b></dt> 
<dd>Return the package private preferences or the global preferences, if no package private locale is set.</dd> 
<dt><b>::msgcat::mcpackagelocale loaded</b></dt> 
<dd>Return the list of locales loaded for this package.</dd> 
<dt><b>::msgcat::mcpackagelocale isset</b></dt> 
<dd>Returns true, if a package private locale is set.</dd> 
<dt><b>::msgcat::mcpackagelocale unset</b></dt> 
<dd>Unset the package private locale and use the global locale. Load and remove locales to adjust the list of loaded locales for the package to the global loaded locales list.</dd> 
<dt><b>::msgcat::mcpackagelocale present</b><i> locale</i></dt> 
<dd>Returns true, if the given locale is loaded for the package.</dd> 
<dt><b>::msgcat::mcpackagelocale clear</b></dt> 
<dd>Clear any loaded locales of the package not present in the package preferences.</dd>
</dl> <h2>CHANGING PACKAGE OPTIONS</h2>
<p>Each package using msgcat has a set of options within <b>msgcat</b>. The package options are described in the next sectionPackage options. Each package option may be set or unset individually using the following ensemble:</p>
<dl> 
<dt><b>::msgcat::mcpackageconfig get</b><i> option</i></dt> 
<dd>Return the current value of the given <i>option</i>. This call returns an error if the option is not set for the package.</dd> 
<dt><b>::msgcat::mcpackageconfig isset</b><i> option</i></dt> 
<dd>Returns 1, if the given <i>option</i> is set for the package, 0 otherwise.</dd> 
<dt><b>::msgcat::mcpackageconfig set</b><i> option value</i></dt> 
<dd>Set the given <i>option</i> to the given <i>value</i>. This may invoke additional actions in dependency of the <i>option</i>. The return value is 0 or the number of loaded packages for the option <b>mcfolder</b>.</dd> 
<dt><b>::msgcat::mcpackageconfig unset</b><i> option</i></dt> 
<dd>Unsets the given <i>option</i> for the package. No action is taken if the <i>option</i> is not set for the package. The empty string is returned.</dd>
</dl> <h3>Package options</h3>
<p>The following package options are available for each package:</p>
<dl> 
<dt><b>mcfolder</b></dt> 
<dd>This is the message folder of the package. This option is set by mcload and by the subcommand set. Both are identical and both return the number of loaded message catalog files.</dd>
</dl> <p>Setting or changing this value will load all locales contained in the preferences valid for the package. This implies also to invoke any set loadcmd (see below).</p>
<p>Unsetting this value will disable message file load for the package.</p> <dl> 
<dt><b>loadcmd</b></dt> 
<dd>This callback is invoked before a set of message catalog files are loaded for the package which has this property set.</dd>
</dl>

<p>This callback may be used to do any preparation work for message file load or to get the message data from another source like a data base. In this case, no message files are used (mcfolder is unset).</p><p>See section <b>callback invocation</b> below. The parameter list appended to this callback is the list of locales to load.</p>
<p>If this callback is changed, it is called with the preferences valid for the package.</p> <dl> 
<dt><b>changecmd</b></dt> 
<dd>This callback is invoked when a default local change was performed. Its purpose is to allow a package to update any dependency on the default locale like showing the GUI in another language.</dd>
</dl>

<p>See the callback invocation section below. The parameter list appended to this callback is <b>mcpreferences</b>. The registered callbacks are invoked in no particular order.</p>
<dl> 
<dt><b>unknowncmd</b></dt> 
<dd>Use a package locale mcunknown procedure instead of the standard version supplied by the msgcat package (<b>msgcat::mcunknown</b>).</dd>
</dl>

<p>The called procedure must return the formatted message which will finally be returned by <b>msgcat::mc</b>.</p><p>A generic unknown handler is used if set to the empty string. This consists of returning the key if no arguments are given. With given arguments, the <b>format</b> command is used to process the arguments.</p>
<p>See section <b>callback invocation</b> below. The appended arguments are identical to <b>msgcat::mcunknown</b>.</p> <h2>Callback invocation</h2>
<p>A package may decide to register one or multiple callbacks, as described above.</p>
<p>Callbacks are invoked, if:</p>
<p>1. the callback command is set,</p>
<p>2. the command is not the empty string,</p>
<p>3. the registering namespace exists.</p>
<p>If a called routine fails with an error, the <b>bgerror</b> routine for the interpreter is invoked after command completion. Only exception is the callback <b>unknowncmd</b>, where an error causes the invoking <b>mc</b>-command to fail with that error.</p> <h2>EXAMPLES</h2>
<p>Packages which display a GUI may update their widgets when the global locale changes. To register to a callback, use:</p> <pre>namespace eval gui {
    msgcat::mcpackageconfig changecmd updateGUI
    proc updateGUI args {
        puts &quot;New locale is '[lindex $args 0]'.&quot;
    }
}
% msgcat::mclocale fr
fr
% New locale is 'fr'.</pre> <p>If locales (or additional locales) are contained in another source like a database, a package may use the load callback and not <b>mcload</b>:</p> <pre>namespace eval db {
    msgcat::mcpackageconfig loadcmd loadMessages
    proc loadMessages args {
        foreach locale $args {
            if {[LocaleInDB $locale]} {
                msgcat::mcmset $locale [GetLocaleList $locale]
            }
        }
    }
}</pre> <p>The <b>clock</b> command implementation uses <b>msgcat</b> with a package locale to implement the command line parameter <b>-locale</b>. Here are some sketches of the implementation:</p>
<p>First, a package locale is initialized and the generic unknown function is deactivated:</p> <pre>msgcat::mcpackagelocale set
msgcat::mcpackageconfig unknowncmd &quot;&quot;</pre><p>As an example, the user requires the week day in a certain locale as follows:</p><pre>clock format [clock seconds] -format %A -locale fr</pre><p><b>clock</b> sets the package locale to <b>fr</b> and looks for the day name as follows:</p><pre>msgcat::mcpackagelocale set $locale
return [lindex [msgcat::mc DAYS_OF_WEEK_FULL] $day]
### Returns &quot;mercredi&quot;</pre><p>Within <b>clock</b>, some message-catalog items are heavy in computation and thus are dynamically cached using:</p><pre>proc ::tcl::clock::LocalizeFormat { locale format } {
    set key FORMAT_$format
    if { [::msgcat::mcexists -exactlocale -exactnamespace $key] } {
        return [mc $key]
    }
    #...expensive computation of format clipped...
    mcset $locale $key $format
    return $format
}</pre> <h2>CREDITS</h2>
<p>The message catalog code was developed by Mark Harrison.</p> <h2>SEE ALSO</h2>
<p>format(3tcl), scan(3tcl), namespace(3tcl), package(3tcl)</p> <h2>KEYWORDS</h2>
<p>internationalization, i18n, localization, l10n, message, text, translation</p>
