---
title: "sssd-systemtap(5)"
name: "sssd-systemtap"
section: "5"
letter: "s"
url: "/docs/linux/man/5-sssd-systemtap/"
description: "sssd-systemtap – SSSD systemtap information"
---

<p>sssd-systemtap – SSSD systemtap information</p> <h2>DESCRIPTION</h2>
<p>This manual page provides information about the systemtap functionality in <b><a href="/docs/linux/man/8-sssd/">sssd</a></b>(8).</p>
<p>SystemTap Probe points have been added into various locations in SSSD code to assist in troubleshooting and analyzing performance related issues.</p>

<p>•Sample SystemTap scripts are provided in /usr/share/sssd/systemtap/</p>

<p>•Probes and miscellaneous functions are defined in /usr/share/systemtap/tapset/sssd.stp and /usr/share/systemtap/tapset/sssd_functions.stp respectively.</p>
 <h2>PROBE POINTS</h2>
<p>The information below lists the probe points and arguments available in the following format:</p>
<p>probe $name</p>
<p>Description of probe point</p> <pre>variable1:datatype
variable2:datatype
variable3:datatype
...
                        </pre> <h3>Database Transaction Probes</h3>
<p>probe sssd_transaction_start</p>
<p>Start of a sysdb transaction, probes the sysdb_transaction_start() function.</p> <pre>nesting:integer
probestr:string
                        </pre> <p>probe sssd_transaction_cancel</p>
<p>Cancellation of a sysdb transaction, probes the sysdb_transaction_cancel() function.</p> <pre>nesting:integer
probestr:string
                        </pre> <p>probe sssd_transaction_commit_before</p>
<p>Probes the sysdb_transaction_commit_before() function.</p> <pre>nesting:integer
probestr:string
                        </pre> <p>probe sssd_transaction_commit_after</p>
<p>Probes the sysdb_transaction_commit_after() function.</p> <pre>nesting:integer
probestr:string
                        </pre> <h3>LDAP Search Probes</h3>
<p>probe sdap_search_send</p>
<p>Probes the sdap_get_generic_ext_send() function.</p> <pre>base:string
scope:integer
filter:string
attrs:string
probestr:string
                        </pre> <p>probe sdap_search_recv</p>
<p>Probes the sdap_get_generic_ext_recv() function.</p> <pre>base:string
scope:integer
filter:string
probestr:string
                        </pre> <p>probe sdap_parse_entry</p>
<p>Probes the sdap_parse_entry() function. It is called repeatedly with every received attribute.</p> <pre>attr:string
value:string
                        </pre> <p>probe sdap_parse_entry_done</p>
<p>Probes the sdap_parse_entry() function. It is called when parsing of received object is finished.</p>
<p>probe sdap_deref_send</p>
<p>Probes the sdap_deref_search_send() function.</p> <pre>base_dn:string
deref_attr:string
probestr:string
                        </pre> <p>probe sdap_deref_recv</p>
<p>Probes the sdap_deref_search_recv() function.</p> <pre>base:string
scope:integer
filter:string
probestr:string
                        </pre> <h3>LDAP Account Request Probes</h3>
<p>probe sdap_acct_req_send</p>
<p>Probes the sdap_acct_req_send() function.</p> <pre>entry_type:int
filter_type:int
filter_value:string
extra_value:string
                       </pre> <p>probe sdap_acct_req_recv</p>
<p>Probes the sdap_acct_req_recv() function.</p> <pre>entry_type:int
filter_type:int
filter_value:string
extra_value:string
                       </pre> <h3>LDAP User Search Probes</h3>
<p>probe sdap_search_user_send</p>
<p>Probes the sdap_search_user_send() function.</p> <pre>filter:string
                       </pre> <p>probe sdap_search_user_recv</p>
<p>Probes the sdap_search_user_recv() function.</p> <pre>filter:string
                       </pre> <p>probe sdap_search_user_save_begin</p>
<p>Probes the sdap_search_user_save_begin() function.</p> <pre>filter:string
                       </pre> <p>probe sdap_search_user_save_end</p>
<p>Probes the sdap_search_user_save_end() function.</p> <pre>filter:string
                       </pre> <h3>Data Provider Request Probes</h3>
<p>probe dp_req_send</p>
<p>A Data Provider request is submitted.</p> <pre>dp_req_domain:string
dp_req_name:string
dp_req_target:int
dp_req_method:int
                       </pre> <p>probe dp_req_done</p>
<p>A Data Provider request is completed.</p> <pre>dp_req_name:string
dp_req_target:int
dp_req_method:int
dp_ret:int
dp_errorstr:string
                       </pre> <h3>MISCELLANEOUS FUNCTIONS</h3>
<p>The information below lists the probe points and arguments available in the following format:</p>
<p>function acct_req_desc(entry_type)</p>
<p>Convert entry_type to string and return string</p>
<p>function sssd_acct_req_probestr(fc_name, entry_type, filter_type, filter_value, extra_value)</p>
<p>Create probe string based on filter type</p>
<p>function dp_target_str(target)</p>
<p>Convert target to string and return string</p>
<p>function dp_method_str(target)</p>
<p>Convert method to string and return string</p> <h2>SAMPLE SYSTEMTAP SCRIPTS</h2>
<p>Start the SystemTap script (<b>stap /usr/share/sssd/systemtap/&lt;script_name&gt;.stp</b>), then perform an identity operation and the script will collect information from probes.</p>
<p>Provided SystemTap scripts are:</p>
<p>dp_request.stp</p>
<p>Monitoring of data provider request performance.</p>
<p>id_perf.stp</p>
<p>Monitoring of <b>id</b> command performance.</p>
<p>ldap_perf.stp</p>
<p>Monitoring of LDAP queries.</p>
<p>nested_group_perf.stp</p>
<p>Performance of nested groups resolving.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-sssd/">sssd</a></b>(8), <b><a href="/docs/linux/man/5-sssd-conf/">sssd.conf</a></b>(5), <b><a href="/docs/linux/man/5-sssd-ldap/">sssd-ldap</a></b>(5), <b>sssd-ldap-attributes</b>(5), <b><a href="/docs/linux/man/5-sssd-krb5/">sssd-krb5</a></b>(5), <b><a href="/docs/linux/man/5-sssd-simple/">sssd-simple</a></b>(5), <b><a href="/docs/linux/man/5-sssd-ipa/">sssd-ipa</a></b>(5), <b><a href="/docs/linux/man/5-sssd-ad/">sssd-ad</a></b>(5), <b>sssd-idp</b>(5), <b><a href="/docs/linux/man/5-sssd-sudo/">sssd-sudo</a></b>(5), <b>sssd-session-recording</b>(5), <b><a href="/docs/linux/man/8-sss_cache/">sss_cache</a></b>(8), <b><a href="/docs/linux/man/8-sss_debuglevel/">sss_debuglevel</a></b>(8), <b><a href="/docs/linux/man/8-sss_obfuscate/">sss_obfuscate</a></b>(8), <b><a href="/docs/linux/man/8-sss_seed/">sss_seed</a></b>(8), <b><a href="/docs/linux/man/8-sssd_krb5_locator_plugin/">sssd_krb5_locator_plugin</a></b>(8), <b><a href="/docs/linux/man/1-sss_ssh_authorizedkeys/">sss_ssh_authorizedkeys</a></b>(1), <b><a href="/docs/linux/man/1-sss_ssh_knownhosts/">sss_ssh_knownhosts</a></b>(1), <b><a href="/docs/linux/man/5-sssd-ifp/">sssd-ifp</a></b>(5), <b><a href="/docs/linux/man/8-pam_sss/">pam_sss</a></b>(8). <b><a href="/docs/linux/man/5-sss_rpcidmapd/">sss_rpcidmapd</a></b>(5) <b>sssd-systemtap</b>(5)</p> <h2>AUTHORS</h2>
<p><b>The SSSD upstream - https://github.com/SSSD/sssd/</b></p>
