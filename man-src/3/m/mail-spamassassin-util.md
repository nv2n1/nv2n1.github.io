---
title: "Mail::SpamAssassin::Util(3)"
name: "mail-spamassassin-util"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-spamassassin-util/"
description: "Mail::SpamAssassin::Util – utility functions"
---

<p>Mail::SpamAssassin::Util – utility functions</p> <h2>DESCRIPTION</h2>
<p>A general class for utility functions. Please use this for functions that stand alone, without requiring a $self object, Portability functions especially.</p>
<p>NOTE: The functions in this module are to be considered private. Their API may change at any point, and it's expected that they'll only be used by other Mail::SpamAssassin modules. (TODO: we should probably revisit this if it's useful for plugin development.)</p>
<p>NOTE: Utility functions should not be changing global variables such as $_, $1, $2, ... $/, etc. unless explicitly documented. If these variables are in use by these functions, they should be localized.</p> <h2>METHODS</h2>
<dl> 
<dt>untaint_var($var)</dt> 
<dd>This sub takes a scalar or a reference to an array, hash, scalar or another reference and recursively untaints all its values (and keys if it's a reference to a hash). It will return the untainted value if requested but to avoid unnecessary copying, the return value should be ignored when working on lists.</dd> 
<dt>is_fqdn_valid($host)</dt> 
<dd>Check for full hostname / FQDN / DNS name validity. IP addresses must be validated with other functions like Constants::IP_ADDRESS. Does not check for valid TLD, use $self-&gt;{main}-&gt;{registryboundaries}-&gt;<b>is_domain_valid()</b> additionally for that. If $is_ascii given and true, skip <b>idn_to_ascii()</b> conversion.</dd> 
<dt>is_valid_utf8($str)</dt> 
<dd>The sub returns true if the provided string of octets represents a syntactically valid UTF-8 string, otherwise a false is returned.</dd> 
<dt>idn_to_ascii($domain)</dt> 
<dd>Given an international domain name with U-labels (UTF-8 or Unicode chars) converts it to ASCII-compatible encoding (ACE). If the argument is in ASCII (or is an invalid IDN), returns it lowercased but otherwise unchanged. The result is always in octets (utf8 flag off) even if the argument was in Unicode characters.</dd> 
<dt>&quot;exit_status_str($stat, $errno)&quot;</dt> 
<dd>map process termination status number to an informative string, and append optional message (dual-valued errno or a string or a number), returning the resulting string</dd> 
<dt>&quot;proc_status_ok($exit_status, $errno, @success)&quot;</dt> 
<dd>check errno to be 0 and a process exit status to be in the list of success status codes, returning true if both are ok, and false otherwise.</dd> 
<dt>parse_rfc822_date($date)</dt> 
<dd>Parses an RFC 2822 formatted date string and returns a Unix timestamp. Takes a date to parse as input and returns a Unix timestamp (seconds since epoch) if the date can be parsed, or undef on failure.</dd> 
<dt>time_to_rfc822_date($timestamp)</dt> 
<dd>Converts a Unix timestamp and returns an RFC 2822 formatted date string.</dd> 
<dt>qp_decode($str)</dt> 
<dd>Decodes a string that has been encoded using the Quoted-Printable content transfer encoding.</dd> 
<dt>extract_ipv4_addr_from_string($str)</dt> 
<dd>Given a string, extract an IPv4 address from it.</dd> 
<dt>reverse_ip_address($ip)</dt> 
<dd>Given a quad-dotted IPv4 address or an IPv6 address, reverses the order of its bytes (IPv4) or nibbles (IPv6), joins them with dots, producing a string suitable for reverse DNS lookups. Returns undef in case of a syntactically invalid IP address.</dd> 
<dt>first_available_module(@module_list)</dt> 
<dd>Return the name of the first module that can be successfully loaded with &quot;require&quot; from the list. Returns &quot;undef&quot; if none are available. <p>This is used instead of &quot;AnyDBM_File&quot; as follows:</p>  <pre>  my $module = Mail::SpamAssassin::Util::first_available_module
                        (qw(DB_File GDBM_File NDBM_File SDBM_File));
  tie %hash, $module, $path, [... args];
    </pre> <p>Note that &quot;SDBM_File&quot; is guaranteed to be present, since it comes with Perl.</p> </dd> 
<dt>&quot;touch_file($file, $args)&quot;</dt> 
<dd>Touch or create a file. <p>Possible args:</p> <p>create_exclusive =&gt; 1 <br/> Create a new empty file safely, only if not existing before</p> </dd> 
<dt>secure_tmpfile()</dt> 
<dd>Generates a filename for a temporary file, opens it exclusively and securely, and returns a filehandle to the open file (opened O_RDWR) and it filename. <p>If it cannot open a file after 20 tries, it returns &quot;undef&quot;.</p> </dd> 
<dt>secure_tmpdir()</dt> 
<dd>Generates a directory for temporary files. Creates it securely and returns the path to the directory. <p>If it cannot create a directory after 20 tries, it returns &quot;undef&quot;.</p> </dd> 
<dt>&quot;compile_regexp($re, $strip_delimiters, $ignore_always_matching)&quot;</dt> 
<dd>Compiles a regular expression pattern for efficient and safe use within SpamAssassin.</dd>
</dl>
