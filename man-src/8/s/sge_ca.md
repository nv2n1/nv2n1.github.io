---
title: "sge_ca(8)"
name: "sge_ca"
section: "8"
letter: "s"
url: "/docs/linux/man/8-sge_ca/"
description: "util/sgeCA/sge_ca – Grid Engine CSP Support control command"
---

<p>util/sgeCA/sge_ca – Grid Engine CSP Support control command</p> <h2>SYNTAX</h2>
<p><b>sge_ca</b> <i>command</i> [<i>command options</i>]</p> <h2>DESCRIPTION</h2>
<p><i><b>sge_ca</b></i> controls a simple Grid Engine Certificate Authority that is used for the special Certificate Security Protocol (CSP) mode. CSP mode improves the security behavior of Grid Engine by enabling OpenSSL secured communication channels and X509v3 certificates for authentication. In addition it is possible to export the key material or to create JKS keystores for the JMX connector. There follows a list of possible commands and command options to give an overview of what functionality is available. For further details about every command refer to the COMMAND DETAILS section.</p> <h2>COMMAND OVERVIEW</h2>
<dl> 
<dt><b>-help</b></dt> 
<dd>Show usage.</dd> 
<dt><b>-init </b>[<i>command options</i>]</dt> 
<dd>Create the infrastructure for a new Grid Engine Certificate Authority with its corresponding files and directories, and a set of keys and certificates for the Grid Engine daemon, root and admin user.</dd> 
<dt><b>-req </b>|<b> -verify </b><i>cert</i> |<b> -sign </b>|<b> -copy </b>[<i>command options</i>]</dt> 
<dd>Manipulate individual keys and certificates.</dd> 
<dt><b>-print </b><i>cert</i> |<b> -printkey</b> <i>key</i> |<b> -printcrl</b> <i>crl</i></dt> 
<dd>Print out certificates, keys and certificate revocation lists in human readable form.</dd> 
<dt><b>-showCaTop </b>|<b> -showCaLocalTop </b>[<i>command options</i>]</dt> 
<dd>Echo the $CATOP or $CALOCALTOP directory. This command is usually run as root on the qmaster host after a CA infrastructure has been created. If &quot;<b>-cadir</b>&quot;, &quot;<b>-catop</b>&quot; or &quot;<b>-calocaltop</b>&quot; are set, the corresponding directories are printed.</dd> 
<dt><b>-usercert</b> <i>user file</i> |<b> -user</b> <i>u</i><b>:</b><i>g</i><b>:</b><i>e</i> |<b> -sdm_daemon</b> <i>u</i><b>:</b><i>g</i><b>:</b><i>e</i> [<i>command options</i>]</dt> 
<dd>Create certificates and keys for a bunch of users contained in <i>user</i> <i>file</i>, a single user, or SDM daemon in the form <i>u</i><b>:</b><i>g</i><b>:</b><i>e</i>.</dd> 
<dt><b>-pkcs12</b> <i>user</i> |<b> -sdm_pkcs12</b> <i>g</i> |<b> -sys_pkcs12 </b>[<i>command options</i>]</dt> 
<dd>Export the certificate and key for user <i>user</i> or SDM daemon <i>g</i> in PKCS12 format and to export the Grid Engine daemon certificate and key in PKCS12 format.</dd> 
<dt><b>-userks </b>|<b> -ks</b> <i>user</i> |<b> -sysks </b>[<i>command options</i>]</dt> 
<dd>Create keystore for all users with a certificate and key, the keystore for a single user <i>user</i>, or the keystore containing the Grid Engine daemon certificate and key.</dd> 
<dt><b>-renew</b> <i>user</i> |<b> -renew_ca </b>|<b> -renew_sys </b>|<b> -renew_sdm</b> <i>g</i> [<i>command options</i>]</dt> 
<dd>Renew the certificate for user <i>user</i>, for the CA, for the Grid Engine daemon, or the SDM daemon with common name <i>g</i>. The old certificate remains valid until it expires. NB. The option of this name was re-named to <b>-rrenew</b> in Grid Engine 8.1.9.</dd> 
<dt><b>-rrenew</b> <i>user</i> |<b> -rrenew_ca </b>|<b> -rrenew_sys </b>|<b> -rrenew_sdm</b> <i>g</i> [<i>command options</i>]</dt> 
<dd>Renew the certificate for user <i>user</i>, for the CA, for the Grid Engine daemon, or the SDM daemon with common name <i>g</i>, and revoke the old ones (updating the revocation list). NB. This requires <b>unique_subject=no</b> in <i>sge_ssl_template.cnf</i>, which is the default for new installations, but might not be set for old ones.</dd> 
<dt><b>-revoke</b> <i>cert</i></dt> 
<dd>Revoke the certificate <i>cert</i>, which should be an actual PEM file, updating the revocation list.</dd>
</dl>
<p>In the above, &quot;<i>command options</i>&quot; is a combination of the following options depending on the command. The COMMAND DETAILS section explains which options are usable for each command.</p>
<dl> 
<dt><b>-days</b> <i>days</i></dt> 
<dd>days of validity of the certificate</dd> 
<dt><b>-sha1</b></dt> 
<dd>Use SHA-1 instead of MD5 as message digest</dd> 
<dt><b>-encryptkey</b></dt> 
<dd>Use DES to encrypt the generated private key with a passphrase. The passphrase is requested when a key is created or used.</dd> 
<dt><b>-outdir</b> <i>dir</i></dt> 
<dd>Write to directory <i>dir</i></dd> 
<dt><b>-cahost</b> <i>host</i></dt> 
<dd>Define CA hostname (CA master host)</dd> 
<dt><b>-cadir</b> <i>dir</i></dt> 
<dd>Define $CALOCALTOP and $CATOP settings as <i>dir</i>.</dd> 
<dt><b>-calocaltop </b><i>dir</i><b></b></dt> 
<dd>Define $CALOCALTOP setting</dd> 
<dt><b>-catop</b> <i>dir</i></dt> 
<dd>Define $CATOP setting</dd> 
<dt><b>-kspwf</b> <i>file</i></dt> 
<dd>Define a keystore password file that contains a password that is used to encrypt the keystore and the keys contained therein</dd> 
<dt><b>-ksout</b> <i>file</i></dt> 
<dd>Define output file to write the keystore to</dd> 
<dt><b>-pkcs12pwf</b> <i>file</i></dt> 
<dd>Define a PKCS12 password file that contains a password that is used to encrypt the PKCS12 export file and the keys contained therein</dd> 
<dt><b>-pkcs12dir</b> <i>dir</i></dt> 
<dd>Define the output directory <i>dir</i> to write the exported PKCS12 format file to. Otherwise the current working directory is used.</dd>
</dl> <h2>COMMAND DETAILS</h2>
<dl> 
<dt><b>sge_ca -init </b>[<b>-cadir</b> <i>dir</i>] [<b>-catop</b> <i>dir</i>] [<b>-calocaltop</b> <i>dir</i>] [<b>-adminuser</b> <i>admin</i>] [<b>-days</b> <i>num days</i>]</dt> 
<dd>The <b>-init</b> command creates a new Grid Engine certificate authority and its corresponding files. Usually &quot;<b>sge_ca -init</b>&quot; is run by user root on the master host. If the options <b>-adminuser</b>, <b>-cadir</b>, <b>-calocaltop</b>, and <b>-catop</b> are not used, and the Grid Engine environment variables SGE_ROOT, SGE_CELL and SGE_QMASTER_PORT are set, the CA directories are created in the following locations: <i>$SGE_ROOT/$SGE_CELL/common/sgeCA</i> (can be overruled by <b>-catop</b> <i>dir</i> or <b>-cadir</b> <i>dir</i>) <br/> <i>/var/lib/sgeCA/port$SGE_QMASTER_PORT/$SGE_CELL</i> or <i>/var/lib/sgeCA/sge_qmaster/$SGE_CELL</i> (can be overruled by <b>-calocaltop</b> <i>dir</i> or <b>-cadir</b> <i>dir</i>). <br/> The following information must be delivered for the site: two letter country code, state, location, e.g. city or your building code, organization (e.g. your company name), organizational unit, e.g. your department, and email address of the CA administrator (you!).</dd>
</dl>
<p>Certificates and keys are generated for the CA itself, the Grid Engine daemon, installation user (usually root), and finally for the admin user.</p>
<p>How and where the certificates and keys are created can be influenced additionally by:</p>
<dl> 
<dt><b>-days</b> <i>days</i></dt> 
<dd>Change the time of validity of the certificates to number of <i>days</i> instead of 365 days</dd> 
<dt><b>-sha1</b></dt> 
<dd>Change the message digest algorithm from MD5 to SHA-1</dd> 
<dt><b>-encryptkey</b></dt> 
<dd>Encrypt the generated keys with a passphrase</dd> 
<dt><b>-adminuser</b> <i>user</i></dt> 
<dd>Use <i>user</i> as admin user</dd> 
<dt><b>-cahost</b> <i>host</i></dt> 
<dd>Use <i>host</i> as the CA master host</dd> 
<dt>[<b>-cadir</b> <i>dir</i>] [<b>-catop</b> <i>dir</i>] [<b>-calocaltop</b> <i>dir</i>]</dt> 
<dd>Set $CATOP and $CALOCALTOP to <i>dir</i> to use something other than the Grid Engine default directories. Either <b>-cadir</b> <i>dir</i> has to be specified to replace $CATOP and $CALOCALTOP by the same directory or <b>-catop</b> <i>dir</i> for $CATOP and <b>-calocaltop</b> <i>dir</i> for $CALOCALTOP.</dd> 
<dt><b>sge_ca -user</b> <i>u</i><b>:</b><i>g</i><b>:</b><i>e</i> [<b>-cadir</b> <i>dir</i>] [<b>-catop</b> <i>dir</i>] [<b>-calocaltop</b> <i>dir</i>] [<b>-adminuser</b> <i>admin</i>] [<b>-days</b> <i>days</i>]</dt> 
<dd>Generate user certificate and keys for <i>u</i><b>:</b><i>g</i><b>:</b><i>e</i>, where <i>u</i> is the user id, <i>g</i> is the &quot;common name&quot; (real name of the user), and <i>e</i> is the user's email address. By default the certificate is valid for 365 days or for <i>days</i>, as specified with <b>-days</b> <i>days</i>. This command is usually run as user root on the qmaster host. $CATOP and $CALOCALTOP may be overruled by <b>-cadir</b>, <b>-catop</b>, and <b>-calocaltop</b>.</dd> 
<dt><b>sge_ca -sdm_daemon</b> <i>u</i><b>:</b><i>g</i><b>:</b><i>e</i></dt> 
<dd>Generate daemon certificate and keys for <i>u</i><b>:</b><i>g</i><b>:</b><i>e</i> with parameters and lifetime as for <b>-user</b>. This command is usually run as user root on the qmaster host.</dd> 
<dt><b>sge_ca -usercert</b> <i>user file</i> [<b>-cadir</b> <i>dir</i>] [<b>-catop</b> <i>dir</i>] [<b>-calocaltop</b> <i>dir</i>] [<b>-adminuser</b> <i>admin</i>] [<b>-days</b> <i>days</i>] [<b>-encryptkey</b>] [<b>-sha1</b>]</dt> 
<dd>Usually <b>sge_ca</b> <b>-usercert</b> <i>user file</i> is run as user root on the master host. The argument <i>user file</i> contains a list of users in the following format:  </dd>
</dl>
<p><br/> eddy:Eddy Smith:eddy@griders.org</p><p><br/> sarah:Sarah Miller:sarah@griders.org</p><p><br/> leo:Leo Lion:leo@griders.org</p><dl> 
 
<dd>where the fields separated by colon are:</dd>
</dl>
<p><br/> Unix user:Gecos field:email address</p><dl> 
<dt><b>sge_ca -renew</b> <i>user</i> [<b>-cadir</b> <i>dir</i>] [<b>-catop</b> <i>dir</i>] [<b>-calocaltop</b> <i>dir</i>] [<b>-adminuser</b> <i>admin</i>] [<b>-days</b> <i>days</i>]</dt> 
<dd>Renew the certificate for <i>user</i>. By default the certificate is extended for 365 days or for <i>days</i> specified with <b>-days</b> <i>days</i>. If the value is negative the certificate becomes invalid. This command is usually run as user root on the qmaster host. $CATOP and $CALOCALTOP may be overruled by <b>-cadir</b>, <b>-catop</b>, and <b>-calocaltop</b>.</dd> 
<dt><b>sge_ca -renew_ca</b> [<b>-cadir</b> <i>dir</i>] [<b>-catop</b> <i>dir</i>] [<b>-calocaltop</b> <i>dir</i>] [<b>-adminuser</b> <i>admin</i>] [<b>-days</b> <i>days</i>]</dt> 
<dd>Renew the CA certificate, similarly to <b>-renew</b>.</dd> 
<dt><b>sge_ca -renew_sys</b> [<b>-cadir</b> <i>dir</i>] [<b>-catop</b> <i>dir</i>] [<b>-calocaltop</b> <i>dir</i>] [<b>-adminuser</b> <i>admin</i>] [<b>-days</b> <i>days</i>]</dt> 
<dd>Renew the Grid Engine daemon certificate, similarly to <b>-renew</b>.</dd> 
<dt><b>sge_ca -renew_sdm</b> <i>g</i> [<b>-cadir</b> <i>dir</i>] [<b>-catop</b> <i>dir</i>] [<b>-calocaltop</b> <i>dir</i>] [<b>-adminuser</b> <i>admin</i>] [<b>-days</b> <i>days</i>]</dt> 
<dd>Renew the SDM daemon certificate of <i>g</i>, where <i>g</i> is the common name of the daemon, similarly to <b>-renew</b>.</dd> 
<dt><b>sge_ca -pkcs12</b> <i>user</i> [<b>-pkcs12pwf</b> <i>file</i>] [<b>-pkcs12dir</b> <i>dir</i>] [<b>-cadir</b> <i>dir</i>] [<b>-catop</b> <i>dir</i>] [<b>-calocaltop</b> <i>dir</i>] [<b>-adminuser</b> <i>admin</i>]</dt> 
<dd>Export certificate and key of user <i>user</i> (Unix user name) in PKCS12 format. This command is usually run as user root on the qmaster host. If <b>-pkcs12pwf</b> <i>file</i> is used, the file and the corresponding key will be encrypted with the password in <i>file</i>. If <b>-pkcs12dir</b> <i>dir</i> is used, the output file is written into <i>dir</i>/<i>user</i>.p12 instead of ./<i>user</i>.p12. $CATOP and $CALOCALTOP may be overruled by <b>-cadir</b>, <b>-catop</b>, and <b>-calocaltop</b>.</dd> 
<dt><b>sge_ca -sys_pkcs12</b> [<b>-pkcs12pwf</b> <i>file</i>] [<b>-pkcs12dir</b> <i>dir</i>] [<b>-cadir</b> <i>dir</i>] [<b>-catop</b> <i>dir</i>] [<b>-calocaltop</b> <i>dir</i>] [<b>-adminuser</b> <i>admin</i>]</dt> 
<dd>Export certificate and key of Grid Engine daemon in PKCS12 format, similarly to <b>-pkcs12</b>.</dd> 
<dt><b>sge_ca -sdm_pkcs12</b> <i>g</i> [<b>-pkcs12pwf</b> <i>file</i>] [<b>-pkcs12dir</b> <i>dir</i>] [<b>-cadir</b> <i>dir</i>] [<b>-catop</b> <i>dir</i>] [<b>-calocaltop</b> <i>dir</i>] [<b>-adminuser</b> <i>admin</i>]</dt> 
<dd>Export certificate and key of SDM daemon with common name <i>g</i> in PKCS12 format,, similarly to <b>-renew</b>.</dd> 
<dt><b>sge_ca -ks</b> <i>user</i> [<b>-ksout</b> <i>file</i>] [<b>-kspwf</b> <i>file</i>] [<b>-cadir</b> <i>dir</i>] [<b>-catop</b> <i>dir</i>] [<b>-calocaltop</b> <i>dir</i>] [<b>-adminuser</b> <i>admin</i>]</dt> 
<dd>Create a keystore containing certificate and key of user <i>user</i> in JKS format where <i>user</i> is the Unix user name. This command is usually run as user root on the qmaster host. If <b>-kspwf</b> <i>file</i> is used the keystore and the corresponding key will be encrypted with the password in <i>file</i>. The <b>-ksout</b> <i>file</i> option specifies the keystore file that is created. If the <b>-ksout</b> <i>file</i> option is missing the default location for the keystore is $CALOCALTOP/userkeys/<i>user</i>/keystore. This command is usually invoked by <b>sge_ca -userks</b>. A prerequisite is a valid JAVA_HOME environment variable setting. $CATOP and $CALOCALTOP may be overruled by <b>-cadir</b>, <b>-catop</b> and <b>-calocaltop</b>.</dd> 
<dt><b>sge_ca -userks</b> [<b>-kspwf</b> <i>file</i>] [<b>-cadir</b> <i>dir</i>] [<b>-catop</b> <i>dir</i>] [<b>-calocaltop</b> <i>dir</i>] [<b>-adminuser</b> <i>admin</i>]</dt> 
<dd>Generate a keystore in JKS format for all users having a key and certificate. This command is usually run as user root on the qmaster host. If <b>-kspwf</b> <i>file</i> is used, the keystore and the corresponding key will be encrypted with the password in <i>file</i>. The keystore files are created in $CALOCALTOP/userkeys/<i>user</i>/keystore. This command is run after user certificates and keys have been created with 0ercert<i> </i><i>userfile</i><i> or if any of the certificates have been renewed. $CATOP and $CALOCALTOP may be overruled by </i><b>-cadir</b><i>, </i><b>-catop</b><i> and </i><b>-calocaltop</b><i>.</i></dd> 
<dt><b>sge_ca -sysks</b> [<b>-kspwf</b> <i>file</i>] [<b>-cadir</b> <i>dir</i>] [<b>-catop</b> <i>dir</i>] [<b>-calocaltop</b> <i>dir</i>] [<b>-adminuser</b> <i>admin</i>]</dt> 
<dd>Generate a keystore containing the Grid Engine daemon certificate and key in JKS format. This command is usually run as user root on the qmaster host. If <b>-kspwf</b> <i>file</i> is used the keystore and the corresponding key will be encrypted with the password in <i>file</i>. The keystore file is created in $CALOCALTOP/private/keystore. $CATOP and $CALOCALTOP may be overruled by <b>-cadir</b>, <b>-catop</b> and <b>-calocaltop</b>.</dd> 
<dt><b>sge_ca -print</b> <i>cert</i></dt> 
<dd>Print a PEM-format certificate <i>cert</i>.</dd> 
<dt><b>sge_ca -printkey</b> <i>key</i></dt> 
<dd>Print a PEM-format key <i>key</i>.</dd> 
<dt><b>sge_ca -printcrl</b> <i>crl</i></dt> 
<dd>Print a PEM-format certificate revocation list <i>crl</i>.</dd> 
<dt><b>sge_ca -req</b> [<b>-cadir</b> <i>dir</i>] [<b>-catop</b> <i>dir</i>] [<b>-calocaltop</b> <i>dir</i>] [<b>-adminuser</b> <i>admin</i>] [<b>-days</b> <i>days</i>] [<b>-encryptkey</b>] [<b>-sha1</b>] [<b>-outdir</b> <i>dir</i>]</dt> 
<dd>Create a private key and a certificate request for the calling user. These are created as newkey.pem and newreq.pem in the current working directory. If the option <i>-outdir</i> <i>dir</i> is specified in addition the files are created in <i>dir</i>.</dd> 
<dt><b>sge_ca -sign</b> [<b>-cadir</b> <i>dir</i>] [<b>-catop</b> <i>dir</i>] [<b>-calocaltop</b> <i>dir</i>] [<b>-adminuser</b> <i>admin</i>] [<b>-days</b> <i>days</i>] [<b>-encryptkey</b>] [<b>-sha1</b>] [<b>-outdir</b> <i>dir</i>]</dt> 
<dd>Sign a certificate request. The CA certificate under $CATOP (default $SGE_ROOT/$SGE_CELL/common/sgeCA), and CA key from $CALOCALTOP (default /var/sgaCA/{port$SGE_QMASTER_PORT|sge_qmaster}/$SGE_CELL) are used for the signature. If $CATOP and $CALOCALTOP are set to a different directory the information there is used. The certificate is created as newcert.pem in the current working directory or in <i>dir</i> if the option <b>-outdir</b> <i>dir</i> has been specified. In addition the option &quot;<b>-days</b> <i>number of days</i>&quot; can be specified to change the default validity from 365 to number of days.</dd> 
<dt><b>sge_ca -verify</b> <i>cert</i> [<b>-cadir</b> <i>dir</i>] [<b>-catop</b> <i>dir</i>] [<b>-calocaltop</b> <i>dir</i>] [<b>-adminuser</b> <i>admin</i>]</dt> 
<dd>Verify a certificate's validity where <i>cert</i> is the certificate in pem format. $CATOP and $CALOCALTOP can be overruled by <b>-cadir</b>, <b>-catop</b> and <b>-calocaltop</b>.</dd> 
<dt><b>sge_ca -copy</b> [<b>-cadir</b> <i>dir</i>] [<b>-catop</b> <i>dir</i>] [<b>-calocaltop</b> <i>dir</i>]</dt> 
<dd>Run by a user to copy their certificate and key on the master host to $HOME/.sge/port$SGE_QMASTER_PORT/$SGE_CELL/certs/cert.pem and the corresponding private key to $HOME/.sge/port$SGE_QMASTER_PORT/$SGE_CELL/private/key.pem, which are used instead of the files in $CATOP and $CALOCALTOP. The command is only recommended for testing purposes, or where $HOME is on a secure shared file system.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt># sge_ca -init -cadir /tmp -sha1 -encryptkey -days 31</dt> 
<dd>Create a CA infrastructure in /tmp with a certificate validity of 31 days using SHA-1 instead of MD5 as message digest. The keys are encrypted and a passphrase has to be entered during the creation of the different keys or during signing a certificate with the created CA key.</dd> 
<dt># sge_ca -usercert /tmp/myusers.txt -cadir /tmp</dt> 
<dd>/tmp/myusers.txt contains <br/> user1:My User:user1@myorg.org <br/> and user1 is a valid Unix user account. Create a key and certificate for user1.</dd> 
<dt># sge_ca -userks -cadir /tmp</dt> 
<dd>Create a keystore for all users of the simple CA. The keystore is stored under /tmp/userkeys/<i>user</i>/keystore.</dd> 
<dt># sge_ca -renew root -cadir /tmp -days -1</dt> 
<dd>Make the root certificate temporarily invalid.</dd> 
<dt># sge_ca -renew_ca -days 365 -cadir /tmp</dt> 
<dd>Renew the CA certificate for 365 days.</dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt><b>SGE_ROOT</b></dt> 
<dd>Specifies the location of the Grid Engine standard configuration files.</dd> 
<dt><b>SGE_CELL</b></dt> 
<dd>If set, specifies the default Grid Engine cell.</dd>
</dl> <h2>RESTRICTIONS</h2>
<p>The command must usually be called with Grid Engine root permissions on the master host. For more details on the permission requirements consult the detailed description for the different commands above.</p> <h2>FILES</h2>
<p><b>sge_ca</b> creates a file tree starting in <b>$CATOP</b> and <b>$CALOCALTOP</b>. The default for <b>$CATOP</b> is usually $SGE_ROOT/$SGE_CELL/common/sgeCA and for <b>$CALOCALTOP</b> /var/lib/sgeCA/{port$SGE_QMASTER_PORT|sge_qmaster}/$SGE_CELL where the subpaths beginning with $ expand to the content of the corresponding environment variable.</p>
<p>In addition there may optionally exist the user certificate in $HOME/.sge/port$SGE_QMASTER_PORT/$SGE_CELL/certs/cert.pem and the corresponding private key in $HOME/.sge/port$SGE_QMASTER_PORT/$SGE_CELL/private/key.pem which are used instead of the files in $CATOP and $CALOCALTOP. (See <b>sge_ca -copy</b> above.)</p>
<p><i>SGE_ROOT/util/sgeCA/sge_ssl_template.cnf</i>: OpenSSL configuration file.</p>
<p><i>SGE_ROOT/util/sgeCA/sge_ssl.cnf</i>: OpenSSL configuration file used for signing.</p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/8-sge_qmaster/">sge_qmaster</a></i>(8).</p> <h2>COPYRIGHT</h2>
<p>See <i><a href="/docs/linux/man/1-sge_intro/">sge_intro</a></i>(1) for a full statement of rights and permissions.</p>
