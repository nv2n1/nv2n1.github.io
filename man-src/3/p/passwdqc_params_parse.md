---
title: "passwdqc_params_parse(3)"
name: "passwdqc_params_parse"
section: "3"
letter: "p"
url: "/docs/linux/man/3-passwdqc_params_parse/"
description: "passwdqc_params_reset, passwdqc_params_load, passwdqc_params_parse, passwdqc_params_free, passwdqc_check, passwdqc_random – password strength checking functions"
---

<p><code>passwdqc_params_reset</code>, <code>passwdqc_params_load</code>, <code>passwdqc_params_parse</code>, <code>passwdqc_params_free</code>, <code>passwdqc_check</code>, <code>passwdqc_random</code> – password strength checking functions</p> <h2>LIBRARY</h2>
<p>Password strength checking library (libpasswdqc, -lpasswdqc)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;passwdqc.h&gt;
typedef struct {
	passwdqc_params_qc_t qc;
	passwdqc_params_pam_t pam;
} passwdqc_params_t;
void
passwdqc_params_reset(passwdqc_params_t *params);
int
passwdqc_params_load(passwdqc_params_t *params, char **reason, const char *pathname);
int
passwdqc_params_parse(passwdqc_params_t *params, char **reason, int argc, const char *const *argv);
void
passwdqc_params_free(passwdqc_params_t *params);
const char *
passwdqc_check(const passwdqc_params_qc_t *params, const char *newpass, const char *oldpass, const struct passwd *pw);
char *
passwdqc_random(const passwdqc_params_qc_t *params);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>passwdqc_params_reset</code>() function initializes the passwdqc_params_t structure specified by <var>params</var> argument to compile-time defaults.</p>
<p>The <code>passwdqc_params_load</code>() function fills in the passwdqc_params_t structure specified by <var>params</var> argument according to the configuration options listed in the file specified by <var>pathname</var> argument. When the passwdqc_params_t structure is no longer needed, the memory allocated by this function should be released using <code>passwdqc_params_free</code>().</p>
<p>The <code>passwdqc_params_parse</code>() function fills in the passwdqc_params_t structure specified by <var>params</var> argument according to the configuration options specified by <var>argc</var> and <var>argv</var> arguments. When the passwdqc_params_t structure is no longer needed, the memory allocated by this function should be released using <code>passwdqc_params_free</code>().</p>
<p>The <code>passwdqc_params_free</code>() function frees the memory allocated by <code>passwdqc_params_load</code>() and <code>passwdqc_params_parse</code>() functions when filling in the passwdqc_params_t structure specified by <var>params</var> argument.</p>
<p>The <code>passwdqc_check</code>() function checks the quality of the passphrase specified by <var>newpass</var> argument according to the configuration specified by <var>params</var> argument. If an optional old passphrase is specified by <var>oldpass</var> argument, <var>newpass</var> is additionally checked against <var>oldpass</var> for similarity. If an optional passwd record is specified by <var>pw</var> argument, <var>newpass</var> is additionally checked whether it is based on the personal login information in the passwd record.</p>
<p>The <code>passwdqc_random</code>() function generates a random passphrase according to the configuration specified by <var>params</var> argument.</p> <h2>RETURN VALUES</h2>
<p>The <code>passwdqc_params_reset</code>() and <code>passwdqc_params_free</code>() functions do not return a value.</p>
<p>Upon successful completion the <code>passwdqc_params_load</code>() and <code>passwdqc_params_parse</code>() functions return 0. Otherwise, -1 is returned and a pointer to dynamically allocated memory containing the error string is assigned to <var>*reason</var>. This memory should be released using <a href="/docs/linux/man/3-free/">free</a>(3) when no longer needed.</p>
<p>Upon successful completion the <code>passwdqc_check</code>() function returns NULL. Otherwise, a string describing the error is returned. The returned string is statically allocated and valid for the lifetime of the program.</p>
<p>Upon successful completion the <code>passwdqc_random</code>() function returns a dynamically allocated string containing the generated passphrase. Otherwise, NULL is returned. The string should be released using <a href="/docs/linux/man/3-free/">free</a>(3) when no longer needed.</p> <h2>FILES</h2>
<p>/etc/passwdqc.conf (not read unless this suggested file location is specified with the <var>pathname</var> argument or with <code>config</code>=<var>/etc/passwdqc.conf</var> configuration option).</p> <h2>EXAMPLES</h2>
<p>The following example shows how to use the libpasswdqc library with system configuration options to check a passphrase.</p> <pre>#include &lt;passwdqc.h&gt;
#include &lt;stdbool.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;stdio.h&gt;

bool
check(const char *newpass, const char *oldpass, const struct passwd *pw)
{
  static const char config[] = &quot;/etc/passwdqc.conf&quot;;
  char *parse_reason;
  const char *check_result = &quot;&quot;;
  passwdqc_params_t params;
  passwdqc_params_reset(&amp;params);
  if (passwdqc_params_load(&amp;params, &amp;parse_reason, config)) {
    fprintf(stderr, &quot;passwdqc_params_load: %s\n&quot;,
      parse_reason ? parse_reason : &quot;Out of memory&quot;);
    free(parse_reason);
    goto out;
  }
  check_result = passwdqc_check(&amp;params.qc, newpass, oldpass, pw);
  if (check_result)
    fprintf(stderr, &quot;passwdqc_check: %s\n&quot;, check_result);
out:
  passwdqc_params_free(&amp;params);
  return !check_result;
}</pre> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/5-passwdqc-conf/">passwdqc.conf</a>(5), <a href="/docs/linux/man/1-pwqcheck/">pwqcheck</a>(1), <a href="/docs/linux/man/1-pwqgen/">pwqgen</a>(1), <a href="/docs/linux/man/8-pam_passwdqc/">pam_passwdqc</a>(8).</p>
<p>https://www.openwall.com/passwdqc/</p> <h2>HISTORY</h2>
<p>The pam_passwdqc module was written for Openwall GNU/*/Linux by Solar Designer. The libpasswdqc library was originally written for ALT GNU/*/Linux by Dmitry V. Levin, reusing code from pam_passwdqc. The <code>passwdqc_params_free</code>() function was added in version 2.0.0 by Solar Designer.</p> <h2>AUTHORS</h2>
<p>This manual page was written by Dmitry V. Levin.</p>
