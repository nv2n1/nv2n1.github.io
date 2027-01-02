---
title: "pacparser_enable_microsoft_extensions(3)"
name: "pacparser_enable_microsoft_extensions"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pacparser_enable_microsoft_extensions/"
description: "pacparser – Library to parse proxy auto-confg (PAC) files."
---

<p>pacparser – Library to parse proxy auto-confg (PAC) files.</p>
<p>API for pacparser library, a library to use proxy auto-config (PAC) files. See project homepage: http://github.com/manugarg/pacparser for more information.</p>
 <h3>Typedefs</h3><p>typedef int(* <b>pacparser_error_printer</b> )(const char *fmt, va_list argp) <br/> <i>Type definition for pacparser_error_printer. </i> <br/>
</p> <h3>Functions</h3><p>int <b>pacparser_init</b> (void) <br/> <i>Initializes pac parser. </i> int <b>pacparser_parse_pac_file</b> (const char *pacfile) <br/> <i>Parses the given PAC file. </i> int <b>pacparser_parse_pac_string</b> (const char *pacstring) <br/> <i>Parses the given PAC script string. </i> int <b>pacparser_parse_pac</b> (const char *pacfile) <br/> <i>Parses the gievn pac file. </i> char * <b>pacparser_find_proxy</b> (const char *url, const char *host) <br/> <i>Finds proxy for the given URL and Host. </i> char * <b>pacparser_just_find_proxy</b> (const char *pacfile, const char *url, const char *host) <br/> <i>Finds proxy for the given PAC file, URL and Host. </i> void <b>pacparser_cleanup</b> (void) <br/> <i>Destroys JavaSctipt context. </i> void <b>pacparser_setmyip</b> (const char *ip) <br/> <i>Sets my IP address. </i> void <b>pacparser_set_error_printer</b> (<b>pacparser_error_printer</b> func) <br/> <i>Sets error printing function. </i> void <b>pacparser_enable_microsoft_extensions</b> (void) <br/> <i>(Deprecated) Enable Microsoft IPv6 PAC extensions. </i> char * <b>pacparser_version</b> (void) <br/> <i>Returns pacparser version. </i> <br/>
</p> <h2>Detailed Description</h2>
<p>API for pacparser library, a library to use proxy auto-config (PAC) files. See project homepage: http://github.com/manugarg/pacparser for more information.</p>

<p><b>Author:</b></p>
<p>Manu Garg manugarg@gmail.com</p> <h2>Function Documentation</h2> <h3>int pacparser_init (void)</h3>
<p>Initializes pac parser.</p>
<p><b>Returns:</b></p>
<p>0 on failure and 1 on success.</p>
<p>Initializes JavaScript engine and does few basic initializations specific to pacparser.</p> <h3>int pacparser_parse_pac_file (const char *pacfile)</h3>
<p>Parses the given PAC file.</p>
<p><b>Parameters:</b></p>
<p><i>pacfile</i> PAC file to parse.</p>
<p><b>Returns:</b></p>
<p>0 on failure and 1 on success.</p>
<p>Reads the given PAC file and evaluates it in the JavaScript context created by pacparser_init.</p> <h3>int pacparser_parse_pac_string (const char *pacstring)</h3>
<p>Parses the given PAC script string.</p>
<p><b>Parameters:</b></p>
<p><i>pacstring</i> PAC string to parse.</p>
<p><b>Returns:</b></p>
<p>0 on failure and 1 on success.</p>
<p>Evaluates the given PAC script string in the JavaScript context created by pacparser_init.</p> <h3>int pacparser_parse_pac (const char *pacfile)</h3>
<p>Parses the gievn pac file.</p>
<p><b>Deprecated</b></p>
<p>Use pacparser_parse_pac_file instead.</p><p><b>Parameters:</b></p>
<p><i>pacfile</i> PAC file to parse.</p>
<p><b>Returns:</b></p>
<p>0 on failure and 1 on success.</p> <p>Same as pacparser_parse_pac_file. Included only for backward compatibility.</p> <h3>char* pacparser_find_proxy (const char *url, const char *host)</h3>
<p>Finds proxy for the given URL and Host.</p>
<p><b>Parameters:</b></p>
<p><i>url</i> URL to find proxy for.
<br/>
<i>host</i> Host part of the URL.</p>
<p><b>Returns:</b></p>
<p>proxy string on success and NULL on error.</p>
<p>Finds proxy for the given URL and Host. This function should be called only after pacparser engine has been initialized (using pacparser_init) and pac script has been parsed (using pacparser_parse_pac_file or pacparser_parse_pac_string).</p> <h3>char* pacparser_just_find_proxy (const char *pacfile, const char *url, const char *host)</h3>
<p>Finds proxy for the given PAC file, URL and Host.</p>
<p><b>Parameters:</b></p>
<p><i>pacfile</i> PAC file to parse.
<br/>
<i>url</i> URL to find proxy for.
<br/>
<i>host</i> Host part of the URL.</p>
<p><b>Returns:</b></p>
<p>proxy string on success and NULL on error.</p>
<p>This function is a wrapper around functions pacparser_init, pacparser_parse_pac_file, pacparser_find_proxy and pacparser_cleanup. If you just want to find out proxy for a given set of pac file, url and host, this is the function to call. This function takes care of all the initialization and cleanup.</p> <h3>void pacparser_cleanup (void)</h3>
<p>Destroys JavaSctipt context. This function should be called once you're done with using pacparser engine.</p> <h3>void pacparser_setmyip (const char *ip)</h3>
<p>Sets my IP address.</p>
<p><b>Parameters:</b></p>
<p><i>ip</i> Custom IP address.</p>
<p>Sets my IP address to a custom value. This is the IP address returned by myIpAddress() javascript function.</p> <h3>void pacparser_set_error_printer (<b>pacparser_error_printer</b>func)</h3>
<p>Sets error printing function.</p>
<p><b>Parameters:</b></p>
<p><i>func</i> Printing function.</p>
<p>Sets error variadic-argument printing function. If not set the messages are printed to stderr. If messages begin with DEBUG: or WARNING:, they are not fatal error messages, otherwise they are. May be called before <b>pacparser_init()</b>.</p> <h3>void pacparser_enable_microsoft_extensions (void)</h3>
<p>(Deprecated) Enable Microsoft IPv6 PAC extensions. Deprecated. IPv6 extension (*Ex functions) are enabled by default now.</p> <h3>char* pacparser_version (void)</h3>
<p>Returns pacparser version.</p>
<p><b>Returns:</b></p>
<p>version string if version defined, '' otherwise.</p>
<p>Version string is determined at the time of build. If built from a released package, version corresponds to the latest release (git) tag. If built from the repository, it corresponds to the head revision of the repo.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for Pacparser from the source code.</p>
