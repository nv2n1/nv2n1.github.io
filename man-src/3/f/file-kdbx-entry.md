---
title: "File::KDBX::Entry(3)"
name: "file-kdbx-entry"
section: "3"
letter: "f"
url: "/docs/linux/man/3-file-kdbx-entry/"
description: "File::KDBX::Entry – A KDBX database entry"
---

<p>File::KDBX::Entry – A KDBX database entry</p> <h2>VERSION</h2>
<p>version 0.906</p> <h2>DESCRIPTION</h2>
<p>An entry in a KDBX database is a record that can contains strings (also called &quot;fields&quot;) and binaries (also called &quot;files&quot; or &quot;attachments&quot;). Every string and binary has a key or name. There is a default set of strings that every entry has:</p>
<ul> <li><b>Title</b></li> <li><b>UserName</b></li> <li><b>Password</b></li> <li><b>URL</b></li> <li><b>Notes</b></li>
</ul>
<p>Beyond this, you can store any number of other strings and any number of binaries that you can use for whatever purpose you want.</p>
<p>There is also some metadata associated with an entry. Each entry in a database is identified uniquely by a UUID. An entry can also have an icon associated with it, and there are various timestamps. Take a look at the attributes to see what's available.</p>
<p>A <b>File::KDBX::Entry</b> is a subclass of File::KDBX::Object. View its documentation to see other attributes and methods available on entries.</p> <h3>Placeholders</h3>
<p>Entry string and auto-type key sequences can have placeholders or template tags that can be replaced by other values. Placeholders can appear like &quot;{PLACEHOLDER}&quot;. For example, a <b>URL</b> string might have a value of &quot;http://example.com?user={USERNAME}&quot;. &quot;{USERNAME}&quot; is a placeholder for the value of the <b>UserName</b> string of the same entry. If the <b>UserName</b> string had a value of &quot;batman&quot;, the <b>URL</b> string would expand to &quot;http://example.com?user=batman&quot;.</p>
<p>Some placeholders take an argument, where the argument follows the tag after a colon but before the closing brace, like &quot;{PLACEHOLDER:ARGUMENT}&quot;.</p>
<p>Placeholders are documented in the KeePass Help Center &lt;https://keepass.info/help/base/placeholders.html&gt;. This software supports many (but not all) of the placeholders documented there.</p>
<p><i>Entry Placeholders</i></p>
<ul> <li>☑ &quot;{TITLE}&quot; - <b>Title</b> string</li> <li>☑ &quot;{USERNAME}&quot; - <b>UserName</b> string</li> <li>☑ &quot;{PASSWORD}&quot; - <b>Password</b> string</li> <li>☑ &quot;{NOTES}&quot; - <b>Notes</b> string</li> <li>☑ &quot;{URL}&quot; - <b>URL</b> string</li> <li>☑ &quot;{URL:SCM}&quot; / &quot;{URL:SCHEME}&quot;</li> <li>☑ &quot;{URL:USERINFO}&quot;</li> <li>☑ &quot;{URL:USERNAME}&quot;</li> <li>☑ &quot;{URL:PASSWORD}&quot;</li> <li>☑ &quot;{URL:HOST}&quot;</li> <li>☑ &quot;{URL:PORT}&quot;</li> <li>☑ &quot;{URL:PATH}&quot;</li> <li>☑ &quot;{URL:QUERY}&quot;</li> <li>☑ &quot;{URL:FRAGMENT}&quot; / &quot;{URL:HASH}&quot;</li> <li>☑ &quot;{URL:RMVSCM}&quot; / &quot;{URL:WITHOUTSCHEME}&quot;</li> <li>☑ &quot;{S:Name}&quot; - Custom string where &quot;Name&quot; is the name or key of the string</li> <li>☑ &quot;{UUID}&quot; - Identifier (32 hexidecimal characters)</li> <li>☑ &quot;{HMACOTP}&quot; - Generate an HMAC-based one-time password (its counter <b>will</b> be incremented)</li> <li>☑ &quot;{TIMEOTP}&quot; - Generate a time-based one-time password</li> <li>☑ &quot;{GROUP_NOTES}&quot; - Notes of the parent group</li> <li>☑ &quot;{GROUP_PATH}&quot; - Full path of the parent group</li> <li>☑ &quot;{GROUP}&quot; - Name of the parent group</li>
</ul>
<p><i>Field References</i></p>
<dl> 
<dt>•</dt> 
<dd>☑ &quot;{REF:Wanted@SearchIn:Text}&quot; - See &quot;resolve_reference&quot; in File::KDBX</dd>
</dl>
<p><i>File path Placeholders</i></p>
<ul> <li>☑ &quot;{APPDIR}&quot; - Program directory path</li> <li>☑ &quot;{FIREFOX}&quot; - Path to the Firefox browser executable</li> <li>☑ &quot;{GOOGLECHROME}&quot; - Path to the Chrome browser executable</li> <li>☑ &quot;{INTERNETEXPLORER}&quot; - Path to the Firefox browser executable</li> <li>☑ &quot;{OPERA}&quot; - Path to the Opera browser executable</li> <li>☑ &quot;{SAFARI}&quot; - Path to the Safari browser executable</li> <li>☒ &quot;{DB_PATH}&quot; - Full file path of the database</li> <li>☒ &quot;{DB_DIR}&quot; - Directory path of the database</li> <li>☒ &quot;{DB_NAME}&quot; - File name (including extension) of the database</li> <li>☒ &quot;{DB_BASENAME}&quot; - File name (excluding extension) of the database</li> <li>☒ &quot;{DB_EXT}&quot; - File name extension</li> <li>☑ &quot;{ENV_DIRSEP}&quot; - Directory separator</li> <li>☑ &quot;{ENV_PROGRAMFILES_X86}&quot; - One of &quot;%ProgramFiles(x86)%&quot; or &quot;%ProgramFiles%&quot;</li>
</ul>
<p><i>Date and Time Placeholders</i></p>
<ul> <li>☑ &quot;{DT_SIMPLE}&quot; - Current local date and time as a sortable string</li> <li>☑ &quot;{DT_YEAR}&quot; - Year component of the current local date</li> <li>☑ &quot;{DT_MONTH}&quot; - Month component of the current local date</li> <li>☑ &quot;{DT_DAY}&quot; - Day component of the current local date</li> <li>☑ &quot;{DT_HOUR}&quot; - Hour component of the current local time</li> <li>☑ &quot;{DT_MINUTE}&quot; - Minute component of the current local time</li> <li>☑ &quot;{DT_SECOND}&quot; - Second component of the current local time</li> <li>☑ &quot;{DT_UTC_SIMPLE}&quot; - Current UTC date and time as a sortable string</li> <li>☑ &quot;{DT_UTC_YEAR}&quot; - Year component of the current UTC date</li> <li>☑ &quot;{DT_UTC_MONTH}&quot; - Month component of the current UTC date</li> <li>☑ &quot;{DT_UTC_DAY}&quot; - Day component of the current UTC date</li> <li>☑ &quot;{DT_UTC_HOUR}&quot; - Hour component of the current UTC time</li> <li>☑ &quot;{DT_UTC_MINUTE}&quot; Minute Year component of the current UTC time</li> <li>☑ &quot;{DT_UTC_SECOND}&quot; - Second component of the current UTC time</li>
</ul>
<p>If the current date and time is &quot;2012-07-25 17:05:34&quot;, the &quot;simple&quot; form would be 20120725170534.</p>
<p><i>Special Key Placeholders</i></p>
<p>Certain placeholders for use in auto-type key sequences are not supported for replacement, but they will remain as-is so that an auto-type engine (not included) can parse and replace them with the appropriate virtual key presses. For completeness, here is the list that the KeePass program claims to support:</p>
<p>&quot;{TAB}&quot;, &quot;{ENTER}&quot;, &quot;{UP}&quot;, &quot;{DOWN}&quot;, &quot;{LEFT}&quot;, &quot;{RIGHT}&quot;, &quot;{HOME}&quot;, &quot;{END}&quot;, &quot;{PGUP}&quot;, &quot;{PGDN}&quot;, &quot;{INSERT}&quot;, &quot;{DELETE}&quot;, &quot;{SPACE}&quot;</p>
<p>&quot;{BACKSPACE}&quot;, &quot;{BREAK}&quot;, &quot;{CAPSLOCK}&quot;, &quot;{ESC}&quot;, &quot;{WIN}&quot;, &quot;{LWIN}&quot;, &quot;{RWIN}&quot;, &quot;{APPS}&quot;, &quot;{HELP}&quot;, &quot;{NUMLOCK}&quot;, &quot;{PRTSC}&quot;, &quot;{SCROLLLOCK}&quot;</p>
<p>&quot;{F1}&quot;, &quot;{F2}&quot;, &quot;{F3}&quot;, &quot;{F4}&quot;, &quot;{F5}&quot;, &quot;{F6}&quot;, &quot;{F7}&quot;, &quot;{F8}&quot;, &quot;{F9}&quot;, &quot;{F10}&quot;, &quot;{F11}&quot;, &quot;{F12}&quot;, &quot;{F13}&quot;, &quot;{F14}&quot;, &quot;{F15}&quot;, &quot;{F16}&quot;</p>
<p>&quot;{ADD}&quot;, &quot;{SUBTRACT}&quot;, &quot;{MULTIPLY}&quot;, &quot;{DIVIDE}&quot;, &quot;{NUMPAD0}&quot;, &quot;{NUMPAD1}&quot;, &quot;{NUMPAD2}&quot;, &quot;{NUMPAD3}&quot;, &quot;{NUMPAD4}&quot;, &quot;{NUMPAD5}&quot;, &quot;{NUMPAD6}&quot;, &quot;{NUMPAD7}&quot;, &quot;{NUMPAD8}&quot;, &quot;{NUMPAD9}&quot;</p>
<p><i>Miscellaneous Placeholders</i></p>
<ul> <li>☒ &quot;{BASE}&quot;</li> <li>☒ &quot;{BASE:SCM}&quot; / &quot;{BASE:SCHEME}&quot;</li> <li>☒ &quot;{BASE:USERINFO}&quot;</li> <li>☒ &quot;{BASE:USERNAME}&quot;</li> <li>☒ &quot;{BASE:PASSWORD}&quot;</li> <li>☒ &quot;{BASE:HOST}&quot;</li> <li>☒ &quot;{BASE:PORT}&quot;</li> <li>☒ &quot;{BASE:PATH}&quot;</li> <li>☒ &quot;{BASE:QUERY}&quot;</li> <li>☒ &quot;{BASE:FRAGMENT}&quot; / &quot;{BASE:HASH}&quot;</li> <li>☒ &quot;{BASE:RMVSCM}&quot; / &quot;{BASE:WITHOUTSCHEME}&quot;</li> <li>☒ &quot;{CLIPBOARD-SET:/Text/}&quot;</li> <li>☒ &quot;{CLIPBOARD}&quot;</li> <li>☒ &quot;{CMD:/CommandLine/Options/}&quot;</li> <li>☑ &quot;{C:Comment}&quot; - Comments are simply replaced by nothing</li> <li>☑ &quot;{ENV:}&quot; and &quot;%ENV%&quot; - Environment variables</li> <li>☒ &quot;{GROUP_SEL_NOTES}&quot;</li> <li>☒ &quot;{GROUP_SEL_PATH}&quot;</li> <li>☒ &quot;{GROUP_SEL}&quot;</li> <li>☒ &quot;{NEWPASSWORD}&quot;</li> <li>☒ &quot;{NEWPASSWORD:/Profile/}&quot;</li> <li>☒ &quot;{PASSWORD_ENC}&quot;</li> <li>☒ &quot;{PICKCHARS}&quot;</li> <li>☒ &quot;{PICKCHARS:Field:Options}&quot;</li> <li>☒ &quot;{PICKFIELD}&quot;</li> <li>☒ &quot;{T-CONV:/Text/Type/}&quot;</li> <li>☒ &quot;{T-REPLACE-RX:/Text/Type/Replace/}&quot;</li>
</ul>
<p>Some of these that remain unimplemented, such as &quot;{CLIPBOARD}&quot;, cannot be implemented portably. Some of these I haven't implemented (yet) just because they don't seem very useful. You can create your own placeholder to augment the list of default supported placeholders or to replace a built-in placeholder handler. To create a placeholder, just set it in the %File::KDBX::PLACEHOLDERS hash. For example:</p>

<pre>    $File::KDBX::PLACEHOLDERS{'MY_PLACEHOLDER'} = sub {
        my ($entry) = @_;
        ...;
    };
</pre>
<p>If the placeholder is expanded in the context of an entry, $entry is the <b>File::KDBX::Entry</b> object in context. Otherwise it is &quot;undef&quot;. An entry is in context if, for example, the placeholder is in an entry's strings or auto-type key sequences.</p>

<pre>    $File::KDBX::PLACEHOLDERS{'MY_PLACEHOLDER:'} = sub {
        my ($entry, $arg) = @_;         #    ^ Notice the colon here
        ...;
    };
</pre>
<p>If the name of the placeholder ends in a colon, then it is expected to receive an argument. During expansion, everything after the colon and before the end of the placeholder is passed to your placeholder handler subroutine. So if the placeholder is &quot;{MY_PLACEHOLDER:whatever}&quot;, $arg will have the value <b>whatever</b>.</p>
<p>An argument is required for placeholders than take one. I.e. The placeholder handler won't be called if there is no argument. If you want a placeholder to support an optional argument, you'll need to set the placeholder both with and without a colon (or they could be different subroutines):</p>

<pre>    $File::KDBX::PLACEHOLDERS{'RAND'} = $File::KDBX::PLACEHOLDERS{'RAND:'} = sub {
        (undef, my $arg) = @_;
        return defined $arg ? rand($arg) : rand;
    };
</pre>
<p>You can also remove placeholder handlers. If you want to disable placeholder expansion entirely, just delete all the handlers:</p>

<pre>    %File::KDBX::PLACEHOLDERS = ();
</pre> <h3>One-time Passwords</h3>
<p>An entry can be configured to generate one-time passwords, both HOTP (HMAC-based) and TOTP (time-based). The configuration storage isn't completely standardized, but this module supports two predominant configuration styles:</p>
<ul> <li>KeePass 2 &lt;https://keepass.info/help/base/placeholders.html#otp&gt;</li> <li>KeePassXC</li>
</ul>
<p><b>NOTE:</b> To use this feature, you must install the suggested dependency:</p>
<dl> 
<dt>•</dt> 
<dd>Pass::OTP</dd>
</dl>
<p>To configure TOTP in the KeePassXC style, there is only one string to set: &quot;otp&quot;. The value should be any valid otpauth URI. When generating an OTP, all of the relevant OTP properties are parsed from the URI.</p>
<p>To configure TOTP in the KeePass 2 style, set the following strings:</p>
<ul> <li>&quot;TimeOtp-Algorithm&quot; - Cryptographic algorithm, one of &quot;HMAC-SHA-1&quot; (default), &quot;HMAC-SHA-256&quot; and &quot;HMAC-SHA-512&quot;</li> <li>&quot;TimeOtp-Length&quot; - Number of digits each one-time password is (default: 6, maximum: 8)</li> <li>&quot;TimeOtp-Period&quot; - Time-step size in seconds (default: 30)</li> <li>&quot;TimeOtp-Secret&quot; - Text string secret, OR</li> <li>&quot;TimeOtp-Secret-Hex&quot; - Hexidecimal-encoded secret, OR</li> <li>&quot;TimeOtp-Secret-Base32&quot; - Base32-encoded secret (most common), OR</li> <li>&quot;TimeOtp-Secret-Base64&quot; - Base64-encoded secret</li>
</ul>
<p>To configure HOTP in the KeePass 2 style, set the following strings:</p>
<ul> <li>&quot;HmacOtp-Counter&quot; - Counting value in decimal, starts on 0 by default and increments when &quot;hmac_otp&quot; is called</li> <li>&quot;HmacOtp-Secret&quot; - Text string secret, OR</li> <li>&quot;HmacOtp-Secret-Hex&quot; - Hexidecimal-encoded secret, OR</li> <li>&quot;HmacOtp-Secret-Base32&quot; - Base32-encoded secret (most common), OR</li> <li>&quot;HmacOtp-Secret-Base64&quot; - Base64-encoded secret</li>
</ul>
<p><b>NOTE:</b> The multiple &quot;Secret&quot; strings are simply a way to store a secret in different formats. Only one of these should actually be set or an error will be thrown.</p>
<p>Here's a basic example:</p>

<pre>    $entry-&gt;string(otp =&gt; 'otpauth://totp/Issuer:user?secret=NBSWY3DP&amp;issuer=Issuer');
    # OR
    $entry-&gt;string('TimeOtp-Secret-Base32' =&gt; 'NBSWY3DP');
    my $otp = $entry-&gt;time_otp;
</pre> <h2>ATTRIBUTES</h2> <h3>foreground_color</h3>
<p>Text color represented as a string of the form &quot;#000000&quot;.</p> <h3>background_color</h3>
<p>Background color represented as a string of the form &quot;#FFFFFF&quot;.</p> <h3>override_url</h3>
<p>TODO</p> <h3>auto_type_enabled</h3>
<p>Whether or not the entry is eligible to be matched for auto-typing.</p> <h3>auto_type_obfuscation</h3>
<p>Whether or not to use some kind of obfuscation when sending keystroke sequences to applications.</p> <h3>auto_type_default_sequence</h3>
<p>The default auto-type keystroke sequence.</p> <h3>auto_type_associations</h3>
<p>An array of window title / keystroke sequence associations.</p>

<pre>    {
        window              =&gt; 'Example Window Title',
        keystroke_sequence  =&gt; '{USERNAME}{TAB}{PASSWORD}{ENTER}',
    }
</pre>
<p>Keystroke sequences can have &quot;Placeholders&quot;, most commonly &quot;{USERNAME}&quot; and &quot;{PASSWORD}&quot;.</p> <h3>quality_check</h3>
<p>Boolean indicating whether the entry password should be tested for weakness and show up in reports.</p> <h3>strings</h3>
<p>Hash with entry strings, including the standard strings as well as any custom ones.</p>

<pre>    {
        # Every entry has these five strings:
        Title    =&gt; { value =&gt; 'Example Entry' },
        UserName =&gt; { value =&gt; 'jdoe' },
        Password =&gt; { value =&gt; 's3cr3t', protect =&gt; true },
        URL      =&gt; { value =&gt; 'https://example.com' }
        Notes    =&gt; { value =&gt; '' },
        # May also have custom strings:
        MySystem =&gt; { value =&gt; 'The mainframe' },
    }
</pre>
<p>There are methods available to provide more convenient access to strings, including &quot;string&quot;, &quot;string_value&quot;, &quot;expand_string_value&quot; and &quot;string_peek&quot;.</p> <h3>binaries</h3>
<p>Files or attachments. Binaries are similar to strings except they have a value of bytes instead of test characters.</p>

<pre>    {
        'myfile.txt'    =&gt; {
            value   =&gt; '...',
        },
        'mysecrets.txt' =&gt; {
            value   =&gt; '...',
            protect =&gt; true,
        },
    }
</pre>
<p>There are methods available to provide more convenient access to binaries, including &quot;binary&quot; and &quot;binary_value&quot;.</p> <h3>history</h3>
<p>Array of historical entries. Historical entries are prior versions of the same entry so they all share the same UUID with the current entry.</p> <h3>notes</h3>
<p>Alias for the <b>Notes</b> string value.</p> <h3>password</h3>
<p>Alias for the <b>Password</b> string value.</p> <h3>title</h3>
<p>Alias for the <b>Title</b> string value.</p> <h3>url</h3>
<p>Alias for the <b>URL</b> string value.</p> <h3>username</h3>
<p>Aliases for the <b>UserName</b> string value.</p> <h2>METHODS</h2> <h3>string</h3>
<pre>    \%string = $entry-&gt;string($string_key);
    $entry-&gt;string($string_key, \%string);
    $entry-&gt;string($string_key, %attributes);
    $entry-&gt;string($string_key, $value); # same as: value =&gt; $value
</pre>
<p>Get or set a string. Every string has a unique (to the entry) key and flags and so are returned as a hash structure. For example:</p>

<pre>    $string = {
        value   =&gt; 'Password',
        protect =&gt; true,    # optional
    };
</pre>
<p>Every string should have a value (but might be &quot;undef&quot; due to memory protection) and these optional flags which might exist:</p>
<dl> 
<dt>•</dt> 
<dd>&quot;protect&quot; - Whether or not the string value should be memory-protected.</dd>
</dl> <h3>string_value</h3>
<pre>    $string = $entry-&gt;string_value($string_key);
</pre>
<p>Access a string value directly. The arguments are the same as for &quot;string&quot;. Returns &quot;undef&quot; if the string is not set or is currently memory-protected. This is just a shortcut for:</p>

<pre>    my $string = do {
        my $s = $entry-&gt;string(...);
        defined $s ? $s-&gt;{value} : undef;
    };
</pre> <h3>expand_string_value</h3>
<pre>    $string = $entry-&gt;expand_string_value($string_key);
</pre>
<p>Same as &quot;string_value&quot; but will substitute placeholders and resolve field references. Any placeholders that do not expand to values are left as-is.</p>
<p>See &quot;Placeholders&quot;.</p>
<p>Some placeholders (notably field references) require the entry be connected to a database and will throw an error if it is not.</p> <h3>expand_notes</h3>
<p>Shortcut equivalent to &quot;-&gt;expand_string_value('Notes')&quot;.</p> <h3>expand_password</h3>
<p>Shortcut equivalent to &quot;-&gt;expand_string_value('Password')&quot;.</p> <h3>expand_title</h3>
<p>Shortcut equivalent to &quot;-&gt;expand_string_value('Title')&quot;.</p> <h3>expand_url</h3>
<p>Shortcut equivalent to &quot;-&gt;expand_string_value('URL')&quot;.</p> <h3>expand_username</h3>
<p>Shortcut equivalent to &quot;-&gt;expand_string_value('UserName')&quot;.</p> <h3>other_strings</h3>
<pre>    $other = $entry-&gt;other_strings;
    $other = $entry-&gt;other_strings($delimiter);
</pre>
<p>Get a concatenation of all non-standard string values. The default delimiter is a newline. This is is useful for executing queries to search for entities based on the contents of these other strings (if any).</p> <h3>string_peek</h3>
<pre>    $string = $entry-&gt;string_peek($string_key);
</pre>
<p>Same as &quot;string_value&quot; but can also retrieve the value from protected-memory if the value is currently protected.</p> <h3>add_auto_type_association</h3>
<pre>    $entry-&gt;add_auto_type_association(\%association);
</pre>
<p>Add a new auto-type association to an entry.</p> <h3>expand_keystroke_sequence</h3>
<pre>    $string = $entry-&gt;expand_keystroke_sequence($keystroke_sequence);
    $string = $entry-&gt;expand_keystroke_sequence(\%association);
    $string = $entry-&gt;expand_keystroke_sequence;    # use default auto-type sequence
</pre>
<p>Get a keystroke sequence after placeholder expansion.</p> <h3>binary</h3>
<pre>    \%binary = $entry-&gt;binary($binary_key);
    $entry-&gt;binary($binary_key, \%binary);
    $entry-&gt;binary($binary_key, %attributes);
    $entry-&gt;binary($binary_key, $value); # same as: value =&gt; $value
</pre>
<p>Get or set a binary. Every binary has a unique (to the entry) key and flags and so are returned as a hash structure. For example:</p>

<pre>    $binary = {
        value   =&gt; '...',
        protect =&gt; true,    # optional
    };
</pre>
<p>Every binary should have a value (but might be &quot;undef&quot; due to memory protection) and these optional flags which might exist:</p>
<dl> 
<dt>•</dt> 
<dd>&quot;protect&quot; - Whether or not the binary value should be memory-protected.</dd>
</dl> <h3>binary_value</h3>
<pre>    $binary = $entry-&gt;binary_value($binary_key);
</pre>
<p>Access a binary value directly. The arguments are the same as for &quot;binary&quot;. Returns &quot;undef&quot; if the binary is not set or is currently memory-protected. This is just a shortcut for:</p>

<pre>    my $binary = do {
        my $b = $entry-&gt;binary(...);
        defined $b ? $b-&gt;{value} : undef;
    };
</pre> <h3>hmac_otp</h3>
<pre>    $otp = $entry-&gt;hmac_otp(%options);
</pre>
<p>Generate an HMAC-based one-time password, or &quot;undef&quot; if HOTP is not configured for the entry. The entry's strings generally must first be unprotected, just like when accessing the password. Valid options are:</p>
<dl> 
<dt>•</dt> 
<dd>&quot;counter&quot; - Specify the counter value</dd>
</dl>
<p>To configure HOTP, see &quot;One-time Passwords&quot;.</p> <h3>time_otp</h3>
<pre>    $otp = $entry-&gt;time_otp(%options);
</pre>
<p>Generate a time-based one-time password, or &quot;undef&quot; if TOTP is not configured for the entry. The entry's strings generally must first be unprotected, just like when accessing the password. Valid options are:</p>
<dl> 
<dt>•</dt> 
<dd>&quot;now&quot; - Specify the value for determining the time-step counter</dd>
</dl>
<p>To configure TOTP, see &quot;One-time Passwords&quot;.</p> <h3>hmac_otp_uri</h3> <h3>time_otp_uri</h3>
<pre>    $uri_string = $entry-&gt;hmac_otp_uri;
    $uri_string = $entry-&gt;time_otp_uri;
</pre>
<p>Get a HOTP or TOTP otpauth URI for the entry, if available.</p>
<p>To configure OTP, see &quot;One-time Passwords&quot;.</p> <h3>size</h3>
<pre>    $size = $entry-&gt;size;
</pre>
<p>Get the size (in bytes) of an entry.</p>
<p><b>NOTE:</b> This is not an exact figure because there is no canonical serialization of an entry. This size should only be used as a rough estimate for comparison with other entries or to impose data size limitations.</p> <h3>history_size</h3>
<pre>    $size = $entry-&gt;history_size;
</pre>
<p>Get the size (in bytes) of all historical entries combined.</p> <h3>prune_history</h3>
<pre>    @removed_historical_entries = $entry-&gt;prune_history(%options);
</pre>
<p>Remove just as many older historical entries as necessary to get under the database limits. The limits are taken from the connected database (if any) or can be overridden with %options:</p>
<ul> <li>&quot;max_items&quot; - Maximum number of historical entries to keep (default: 10, no limit: -1)</li> <li>&quot;max_size&quot; - Maximum total size (in bytes) of historical entries to keep (default: 6 MiB, no limit: -1)</li> <li>&quot;max_age&quot; - Maximum age (in days) of historical entries to keep (default: 365, no limit: -1)</li>
</ul> <h3>add_historical_entry</h3>
<pre>    $entry-&gt;add_historical_entry($entry);
</pre>
<p>Add an entry to the history.</p> <h3>remove_historical_entry</h3>
<pre>    $entry-&gt;remove_historical_entry($historical_entry);
</pre>
<p>Remove an entry from the history.</p> <h3>current_entry</h3>
<pre>    $current_entry = $entry-&gt;current_entry;
</pre>
<p>Get an entry's current entry. If the entry itself is current (not historical), itself is returned.</p> <h3>is_current</h3>
<pre>    $bool = $entry-&gt;is_current;
</pre>
<p>Get whether or not an entry is considered current (i.e. not historical). An entry is current if it is directly in the parent group's entry list.</p> <h3>is_historical</h3>
<pre>    $bool = $entry-&gt;is_historical;
</pre>
<p>Get whether or not an entry is considered historical (i.e. not current).</p>
<p>This is just the inverse of &quot;is_current&quot;.</p> <h3>remove</h3>
<pre>    $entry = $entry-&gt;remove;
</pre>
<p>Remove an entry from its parent group. If the entry is historical, remove it from the history of the current entry. If the entry is current, this behaves the same as &quot;remove&quot; in File::KDBX::Object.</p> <h3>searching_enabled</h3>
<pre>    $bool = $entry-&gt;searching_enabled;
</pre>
<p>Get whether or not an entry may show up in search results. This is determine from the entry's parent group's &quot;effective_enable_searching&quot; in File::KDBX::Group value.</p>
<p>Throws if entry has no parent group or if the entry is not connected to a database.</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website &lt;https://github.com/chazmcgarvey/File-KDBX/issues&gt;</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>AUTHOR</h2>
<p>Charles McGarvey &lt;ccm@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2022 by Charles McGarvey.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
