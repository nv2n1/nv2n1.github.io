---

title: "ldns_key_new_frm_algorithm(3)"
name: "ldns_key_new_frm_algorithm"
section: "3"
letter: "l"
url: "/docs/linux/man/3-ldns_key_new_frm_algorithm/"
description: "ldns_key_new, ldns_key_new_frm_algorithm, ldns_key_new_frm_fp, ldns_key_new_frm_fp_l, ldns_key_new_frm_fp_rsa, ldns_key_new_frm_fp_rsa_l, ldns_key_new_frm_fp_dsa, ldns_key_new_frm_fp_dsa_l – create a ldns_key"
---

<p>ldns_key_new, ldns_key_new_frm_algorithm, ldns_key_new_frm_fp, ldns_key_new_frm_fp_l, ldns_key_new_frm_fp_rsa, ldns_key_new_frm_fp_rsa_l, ldns_key_new_frm_fp_dsa, ldns_key_new_frm_fp_dsa_l – create a ldns_key</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;stdbool.h&gt;
#include &lt;ldns/ldns.h&gt;
ldns_key* ldns_key_new(void);
ldns_key* ldns_key_new_frm_algorithm(ldns_signing_algorithm a, uint16_t size);
ldns_status ldns_key_new_frm_fp(ldns_key **k, FILE *fp);
ldns_status ldns_key_new_frm_fp_l(ldns_key **k, FILE *fp, int *line_nr);
RSA* ldns_key_new_frm_fp_rsa(FILE *fp);
RSA* ldns_key_new_frm_fp_rsa_l(FILE *fp, int *line_nr);
DSA* ldns_key_new_frm_fp_dsa(FILE *fp);
DSA* ldns_key_new_frm_fp_dsa_l(FILE *fp, int *line_nr);</code></pre><h2>DESCRIPTION</h2>
<p><i>ldns_key_new</i>() Creates a new empty key structure <br/> Returns a new ldns_key * structure</p>
<p><i>ldns_key_new_frm_algorithm</i>() Creates a new key based on the algorithm</p>
<p><b>a</b>: The algorithm to use <br/> <b>size</b>: the number of bytes for the keysize <br/> Returns a new ldns_key structure with the key</p>
<p><i>ldns_key_new_frm_fp</i>() Creates a new priv key based on the contents of the file pointed by fp.</p>
<p>The file should be in Private-key-format v1.x.</p>
<p><b>k</b>: the new ldns_key structure <br/> <b>fp</b>: the file pointer to use <br/> Returns an error or LDNS_STATUS_OK</p>
<p><i>ldns_key_new_frm_fp_l</i>() Creates a new private key based on the contents of the file pointed by fp</p>
<p>The file should be in Private-key-format v1.x.</p>
<p><b>k</b>: the new ldns_key structure <br/> <b>fp</b>: the file pointer to use <br/> <b>line_nr</b>: pointer to an integer containing the current line number (for debugging purposes) <br/> Returns an error or LDNS_STATUS_OK</p>
<p><i>ldns_key_new_frm_fp_rsa</i>() frm_fp helper function. This function parses the remainder of the (RSA) priv. key file generated from bind9 <br/> <b>fp</b>: the file to parse <br/> Returns NULL on failure otherwise a RSA structure</p>
<p><i>ldns_key_new_frm_fp_rsa_l</i>() frm_fp helper function. This function parses the remainder of the (RSA) priv. key file generated from bind9 <br/> <b>fp</b>: the file to parse <br/> <b>line_nr</b>: pointer to an integer containing the current line number (for debugging purposes) <br/> Returns NULL on failure otherwise a RSA structure</p>
<p><i>ldns_key_new_frm_fp_dsa</i>() frm_fp helper function. This function parses the remainder of the (DSA) priv. key file <br/> <b>fp</b>: the file to parse <br/> Returns NULL on failure otherwise a RSA structure</p>
<p><i>ldns_key_new_frm_fp_dsa_l</i>() frm_fp helper function. This function parses the remainder of the (DSA) priv. key file <br/> <b>fp</b>: the file to parse <br/> <b>line_nr</b>: pointer to an integer containing the current line number (for debugging purposes) <br/> Returns NULL on failure otherwise a RSA structure</p> <h2>AUTHOR</h2>
<p>The ldns team at NLnet Labs.</p>
 <h2>REPORTING BUGS</h2>
<p>Please report bugs to dns-team@nlnetlabs.nl or on GitHub at https://github.com/NLnetLabs/ldns/issues</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (c) 2004 - 2006 NLnet Labs.</p>
<p>Licensed under the BSD License. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
 <h2>SEE ALSO</h2>
<p><i>ldns_key</i>. And <b>perldoc Net::DNS</b>, <b>RFC1034</b>, <b>RFC1035</b>, <b>RFC4033</b>, <b>RFC4034</b> and <b>RFC4035</b>.</p> <h2>REMARKS</h2>
<p>This manpage was automatically generated from the ldns source code.</p>
