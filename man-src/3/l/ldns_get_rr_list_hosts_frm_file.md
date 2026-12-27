---

title: "ldns_get_rr_list_hosts_frm_file(3)"
name: "ldns_get_rr_list_hosts_frm_file"
section: "3"
letter: "l"
url: "/docs/linux/man/3-ldns_get_rr_list_hosts_frm_file/"
description: "ldns_get_rr_list_hosts_frm_file, ldns_get_rr_list_hosts_frm_fp, ldns_get_rr_list_hosts_frm_fp_l – parse /etc/hosts file"
---

<p>ldns_get_rr_list_hosts_frm_file, ldns_get_rr_list_hosts_frm_fp, ldns_get_rr_list_hosts_frm_fp_l – parse /etc/hosts file</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;stdbool.h&gt;
#include &lt;ldns/ldns.h&gt;
ldns_rr_list* ldns_get_rr_list_hosts_frm_file(char *filename);
ldns_rr_list* ldns_get_rr_list_hosts_frm_fp(FILE *fp);
ldns_rr_list* ldns_get_rr_list_hosts_frm_fp_l(FILE *fp, int *line_nr);</code></pre><h2>DESCRIPTION</h2>
<p><i>ldns_get_rr_list_hosts_frm_file</i>() wade through fp (a /etc/hosts like file) and return a rr_list containing all the defined hosts in there <br/> <b>filename</b>: the filename to use (NULL for /etc/hosts) <br/> Returns ldns_rr_list * with the names</p>
<p><i>ldns_get_rr_list_hosts_frm_fp</i>() wade through fp (a /etc/hosts like file) and return a rr_list containing all the defined hosts in there <br/> <b>fp</b>: the file pointer to use <br/> Returns ldns_rr_list * with the names</p>
<p><i>ldns_get_rr_list_hosts_frm_fp_l</i>() wade through fp (a /etc/hosts like file) and return a rr_list containing all the defined hosts in there <br/> <b>fp</b>: the file pointer to use <br/> <b>line_nr</b>: pointer to an integer containing the current line number (for debugging purposes) <br/> Returns ldns_rr_list * with the names</p> <h2>AUTHOR</h2>
<p>The ldns team at NLnet Labs.</p>
 <h2>REPORTING BUGS</h2>
<p>Please report bugs to dns-team@nlnetlabs.nl or on GitHub at https://github.com/NLnetLabs/ldns/issues</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (c) 2004 - 2006 NLnet Labs.</p>
<p>Licensed under the BSD License. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
 <h2>SEE ALSO</h2>
<p><i>ldns_rr_list</i>, <i>ldns_rr</i>. And <b>perldoc Net::DNS</b>, <b>RFC1034</b>, <b>RFC1035</b>, <b>RFC4033</b>, <b>RFC4034</b> and <b>RFC4035</b>.</p> <h2>REMARKS</h2>
<p>This manpage was automatically generated from the ldns source code.</p>
