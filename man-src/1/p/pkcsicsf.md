---

title: "pkcsicsf(1)"
name: "pkcsicsf"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pkcsicsf/"
description: "pkcsicsf – configuration utility for the ICSF token"
---

<p>pkcsicsf – configuration utility for the ICSF token</p>
 <h2>SYNOPSIS</h2>
<pre><code>pkcsicsf [-h] [-l|-a token name] [-b BINDDN] [-c client-cert-file] [-C CA-cert-file] [-k privatekey] [-m mechanism] [-u URI]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>pkcsicsf</b> utility lists available ICSF tokens and allows user to add one specific ICSF token to opencryptoki.</p>
<p>The ICSF token must be added first to opencryptoki. This creates an entry in the opencryptoki.conf file for the ICSF token. It also creates <br/> a <i>token_name.conf</i> configuration file in the same directory as the opencryptoki.conf file, containing ICSF specific information. This information is read by the ICSF token.</p>
<p>The ICSF token must bind and authenticate to an LDAP server. The supported authentication mechanisms are simple and sasl. One of these mechanisms must be entered when listing the available ICSF tokens or when adding an ICSF token. Opencryptoki currently supports adding only one ICSF token.</p>
<p>The system admin can either allow the ldap calls to utilize existing ldap configs, such as ldap.conf or .ldaprc for bind and authentication information or set the bind and authentication information within opencryptoki by using this utility and its options. The information will then be placed in the <i>token_name.conf</i> file to be used in the ldap calls. When using simple authentication, the user will be prompted for the racf password when listing or adding a token.</p>
<p>The <b>pkcsicsf</b> utility must be run as root when adding an ICSF token to opencryptoki.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b> <i>token name</i></dt> 
<dd>add the specified ICSF token to opencryptoki.</dd> 
<dt><b>-b</b> <i>BINDND</i></dt> 
<dd>the distinguish name to bind when using simple authentication</dd> 
<dt><b>-c</b> <i>client-cert-file</i></dt> 
<dd>the client certificate file when using SASL authentication</dd> 
<dt><b>-C</b> <i>CA-cert-file</i></dt> 
<dd>the CA certificate file when using SASL authentication</dd> 
<dt><b>-h</b></dt> 
<dd>show usage information</dd> 
<dt><b>-k</b> <i>privatekey</i></dt> 
<dd>the client private key file when using SASL authentication</dd> 
<dt><b>-m</b> <i>mechanism</i></dt> 
<dd>the authentication mechanism to use when binding to the LDAP server (this should be either <b>simple</b> or <b>sasl</b>)</dd> 
<dt><b>-l</b></dt> 
<dd>list available ICSF tokens</dd> 
<dt><b>-h</b></dt> 
<dd>show usage information  </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>/etc/opencryptoki/opencryptoki.conf</dt> 
<dd>the opencryptoki config file containing token configuration information</dd> 
<dt>/etc/opencryptoki/<i>token_name.conf</i></dt> 
<dd>contains ICSF configuration information for the ICSF token  </dd>
</dl> <h2>SEE ALSO</h2>
<dl> 
<dt><b><a href="/docs/linux/man/7-opencryptoki/">opencryptoki</a></b>(7),</dt> 
 
<dt><b><a href="/docs/linux/man/8-pkcsslotd/">pkcsslotd</a></b>(8).</dt> 
 
<dt><b>pkcsconf</b>(8).</dt> 

</dl>
