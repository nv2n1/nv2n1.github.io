---
title: "mutt_ldap_query(1)"
name: "mutt_ldap_query"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mutt_ldap_query/"
description: "mutt_ldap_query – Query LDAP server for Mutt mail-reader"
---

<p>mutt_ldap_query – Query LDAP server for Mutt mail-reader</p> <h2>SYNOPSIS</h2>
<pre><code>mutt_ldap_query.pl [options] &lt;name_to_query&gt; [[&lt;other_name_to_query&gt;] ...]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>--config=config_file</b> or <b>-c config_file</b></dt> 
<dd>specify an alternate resource file other than the system ones (<i>/etc/lbdb_ldap.rc</i> or <i>/etc/mutt_ldap_query.rc</i>) or default personal ones (<i>$XDG_CONFIG_HOME</i><i>/lbdb/ldap.rc</i>, <i></i><i>$HOME</i><i>/.lbdb/ldap.rc</i> or <i></i><i>$HOME</i><i>/.mutt_ldap_query.rc</i>).</dd> 
<dt><b>--server=ldap_server</b> or <b>-ls ldap_server</b></dt> 
<dd>hostname of your ldap server. You can also use an ldap://foo[:port] or ldaps://foo[:port] URL here to talk to different ports or SSL encrypted servers. Or use ldapi://%2fvar%2flib%2fldap_sock to access an ldap server via a socket (use %2f as as replacement for a slash in the file name).</dd> 
<dt><b>--search_base=ldap_search_base</b> or <b>-sb ldap_search_base</b></dt> 
<dd>use &lt;search_base&gt; as the starting point for the search instead of the default.</dd> 
<dt><b>--search_fields=ldap_search_fields</b> or <b>-sf ldap_search_fields</b></dt> 
<dd>list of the fields on which the query will be performed.</dd> 
<dt><b>--expected_answers=ldap_expected_answers</b> or <b>-ea ldap_expected_answers</b></dt> 
<dd>list of the fields expected as the answer of the ldap server that will be used for composing the output of the script.</dd> 
<dt><b>--format_email=result_format_email</b> or <b>-fe result_format_email</b></dt> 
<dd>format to be used for composing the email output result. It has to be based on the expected ldap server answers and can use variable containers of the form ${variable} where variable belongs to the &lt;ldap_expected_answers&gt; set.</dd> 
<dt><b>--format_realname=result_format_realname</b> or <b>-fr result_format_realname</b></dt> 
<dd>format to be used for composing the realname output result. It has to be based on the expected ldap server answers and can use variable containers of the form ${variable} where variable belongs to the &lt;ldap_expected_answers&gt; set.</dd> 
<dt><b>--format_comment=result_format_comment</b> or <b>-fc result_format_comment</b></dt> 
<dd>format to be used for composing the comment output result. It has to be based on the expected ldap server answers and can use variable containers of the form ${variable} where variable belongs to the &lt;ldap_expected_answers&gt; set.</dd> 
<dt><b>--bind_dn=bind_distinguished_name</b> or <b>-bd bind_distinguished_name</b></dt> 
<dd>the destinguished name of the user who binds to the LDAP server. Leave it empty for an anonmyous bind.</dd> 
<dt><b>--bind_password=secret</b> or <b>-bp secret</b></dt> 
<dd>the bind password for binding to the LDAP server. Leave it empty for an anonmyous bind.</dd> 
<dt><b>--tls=1</b> or <b>--tls=0</b></dt> 
<dd>enable or disable transport layer security (TLS).</dd> 
<dt><b>--sasl_mech=mechanism</b> or <b>-sm mechanism</b></dt> 
<dd>the SASL mechanism, for example GSSAPI (empty string to turn off).</dd> 
<dt><b>--scope=ldap_scope</b></dt> 
<dd>The default search applies to the whole tree. Specifying the optional scope parameter allows the search to be limited in various ways. Some valid values include: 'base', 'one', 'sub', 'subtree', 'children'. See the Net::LDAP CPAN documentation for more information.</dd> 
<dt><b>--nickname=ldap_server_nickname</b> or <b>-n ldap_server_nickname</b></dt> 
<dd>shortcut for avoiding to use all the previous options by using the script builtin or alternate config file table of common servers and associated options. All the required parameters are then derived by performing a &lt;lbdb_server_nickname&gt; lookup.</dd> 
<dt><b>--debug</b> or <b>-d</b></dt> 
<dd>turn on debugging messages.</dd> 
<dt><b>--help</b> or <b>-?</b> or <b>-h</b> or <b>--man</b> or <b>-m</b></dt> 
<dd>generates this help message.</dd> 
<dt><b>--ignorant</b> or <b>-i</b></dt> 
<dd>ignorant mode: search using wildcard for *name_to_query* (requires a longer processing from LDAP server but is quite convenient :).</dd> 
<dt><b>--lbdb_output</b> or <b>-l</b></dt> 
<dd>suppress number of matches output (suited for interfacing with little brother database https://www.spinnaker.de/lbdb/)</dd> 
<dt><b>--version</b> or <b>-v</b></dt> 
<dd>show the version.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>mutt_ldap_query</b> performs ldap queries using either ldapsearch command or the perl-ldap module and it outputs the required formatted data for feeding mutt when using its &quot;External Address Query&quot; feature.</p>
<p>The output of the script consists in 3 fields separated with tabs: the email address, the name of the person and a comment.</p> <h2>INTERFACING WITH MUTT</h2>
<p>This perl script can be interfaced with mutt by defining in your .muttrc:</p>

<pre>    set query_command = &quot;mutt_ldap_query.pl %s&quot;
</pre>
<p>Multiple requests are supported: the &quot;Q&quot; command of mutt accepts as argument a list of queries (e.g. &quot;Gosse de\ Courville&quot;).</p>
<p>Alternatively mutt_ldap_query can be interfaced with the more generic little brother database query program (https://www.spinnaker.de/lbdb/) using:</p>

<pre>    set query_command = &quot;lbdbq %s&quot;
</pre>
<p>and by specifying in your ~/.lbdb/lbdbrc file another method of query just adding to the METHODS variable the m_ldap module e.g.:</p>

<pre>    METHODS='m_inmail m_passwd m_ldap m_muttalias m_finger'
</pre>
<p>and the right path to access m_ldap in MODULES_PATH, e.g. if you moved <i>m_ldap</i> in <i>~/.lbdb/modules</i>:</p>

<pre>    MODULES_PATH=&quot;/usr/local/lib $HOME/.lbdb/modules&quot;
</pre>
<p>Just make sure to use the correct path for calling mutt_ldap_query in the m_ldap script.</p> <h2>RESOURCE FILE FORMAT</h2>
<p>mutt_ldap_query is now fully customizable using an external resource file. By default mutt_ldap_query parses the system definition file located generally at <i>/etc/mutt_ldap_query.rc</i> or <i>/usr/local/etc/mutt_ldap_query.rc</i> and also the user one: <i>$HOME</i><i>/.mutt_ldap_query.rc</i>.</p>
<p>Instead of using command line options, the user can redefine all the variables using the resource file by two manners in order to match his site configuration. A file example is provided below:</p>

<pre>    # The format of each entry of the ldap server database is the following:
    # LDAP_NICKNAME =&gt; ['LDAP_SERVER', 
    #                   'LDAP_SEARCH_BASE',
    #                   'LDAP_SEARCH_FIELDS',
    #                   'LDAP_EXPECTED_ANSWERS',
    #                   'LDAP_RESULT_EMAIL',
    #                   'LDAP_RESULT_REALNAME',
    #                   'LDAP_RESULT_COMMENT'],
    # a practical illustrating example being:
    #  debian   =&gt; ['ldaps://db.debian.org',
    #               'ou=users,dc=debian,dc=org',
    #               'uid cn sn ircnick gecos',
    #               'uid cn sn ircnick',
    #               '${uid}@debian.org',
    #               '${cn} ${sn}',
    #               '${ircnick}',
    #               1],
    # the output of the query will be then: 
    # ${uid}@debian.org\t${cn} ${sn}\t${ircnick} (i.e.: email name comment)
    # (Note, that db.debian.org stores the firstname (instead of the common
    # name) in cn, while the common name is only in gecos field (as a prefix),
    # so we have to search gecos and enable ignorant flag to support wildcard
    # search)
    # warning this database will erase default script builtin
    %ldap_server_db = (
      'four11'          =&gt; ['ldap.four11.com',
                            'c=US',
                            'givenname sn cn mail',
                            'givenname cn sn mail o',
                            '${mail}',
                            '${givenname} ${sn}',
                            '${o}' ],
      'infospace'       =&gt; ['ldap.infospace.com',
                            'c=US',
                            'givenname sn cn mail',
                            'givenname cn sn mail o',
                            '${mail}',
                            '${givenname} ${sn}',
                            '${o}' ],
      'whowhere'        =&gt; ['ldap.whowhere.com',
                            'c=US',
                            'givenname sn cn mail',
                            'givenname cn sn mail o',
                            '${mail}',
                            '${givenname} ${sn}',
                            '${o}' ],
      'bigfoot'         =&gt; ['ldap.bigfoot.com',
                            'c=US',
                            'givenname sn cn mail'
                           , 'givenname cn sn mail o'
                           , '${mail}'
                           , '${givenname} ${sn}',
                            '${o}' ],
      'switchboard'     =&gt; ['ldap.switchboard.com',
                            'c=US',
                            'givenname sn cn mail'
                           , 'givenname cn sn mail o',
                            '${mail}',
                            '${givenname} ${sn}',
                            '${o}' ],
      'infospacebiz'    =&gt; ['ldapbiz.infospace.com',
                            'c=US',
                            'givenname sn cn mail',
                            'givenname cn sn mail o',
                            '${mail}',
                            '${givenname} ${sn}',
                            '${o}' ],
    );
    # hostname of your ldap server
    $ldap_server = 'ldap.four11.com';
    # ldap base search
    $search_base = 'c=US';
    # list of the fields that will be used for the query
    $ldap_search_fields = 'givenname sn cn mail';
    # list of the fields that will be used for composing the answer
    $ldap_expected_answers = 'givenname sn cn mail o';
    # format of the email result based on the expected answers of the ldap query
    $ldap_result_email = '${mail}';
    # format of the realname result based on the expected answers of the ldap query
    $ldap_result_realname = '${givenname} ${sn}';
    # format of the comment result based on the expected answers of the ldap query
    $ldap_result_comment = '(${o})';
</pre> <h2>EXAMPLES OF QUERIES</h2>
<pre>    mutt_ldap_query.pl --ldap_server='ldap.mot.com' \
       --search_base='ou=employees, o=Motorola,c=US' \
       --ldap_search_fields='commonName gn sn cn uid' \
       --ldap_expected_answers='gn sn preferredRfc822Recipient ou c telephonenumber' \
       --ldap_result_email='${preferredRfc822Recipient}' \
       --ldap_result_realname='${gn} ${sn}' \
       --ldap_result_comment='(${telephonenumber}) ${ou} ${c}' \
       Gosse de\ Courville
</pre>
<p>performs a query using the ldap server ldap.mot.com using the following searching base 'ou=employees, o=Motorola,c=US' and performing a search on the fields 'commonName gn sn cn uid' for 'Gosse' and then &quot;de Courville&quot; looking for the following answers 'gn sn preferredRfc822Recipient ou c telephonenumber'. Based on this answers, mutt_ldap_query will return a list of entries identified of the form:</p>

<pre>  &lt;${preferredRfc822Recipient}&gt;\t${gn} ${sn}\t(${telephonenumber}) ${ou} ${c}
</pre>
<p>where ${} variables should be considered as containers that are replaced by the results of the query. The previous query can be greatly simplified by using the ldap server mini database feature of the resource file introducing for example a nickname.</p>

<pre>    mutt_ldap_query.pl --ldap_server_nickname='motorola' Gosse de\ Courville
</pre>
<p>When not sure of the full name (i.e. it should contain Courville) the ignorant mode is useful since the query will be performed using wildcards, i.e. *Courville* in the following case:</p>

<pre>    mutt_ldap_query.pl --ignorant Courville
</pre> <h2>WHERE TO GET IT</h2>
<p>The latest version can be retrieved at <br/> ftp://ftp.mutt.org/pub/mutt/contrib or <br/> http://www.courville.org/</p>
<p>Note that now the script is integrated in the latest version of the little brother database available at https://www.spinnaker.de/lbdb/. It is thus easier to use through this standard package than to hand customize it to fit your system/distribution needs.</p> <h2>REFERENCES</h2>
<ul> <li>perl-ldap module <br/> http://perl-ldap.sourceforge.net/</li> <li>mutt is the ultimate email client <br/> http://www.mutt.org/</li> <li>historical Brandon Blong's &quot;External Address Query&quot; feature patch for mutt <br/> http://www.fiction.net/blong/programs/mutt/#query</li> <li>little brother database is an interface query program for mutt that allow multiple searches for email addresses based on external query scripts just like this one 8-) <br/> https://www.spinnaker.de/lbdb/</li>
</ul> <h2>AUTHORS</h2>
<p>Marc de Courville &lt;marc@courville.org&gt; and the various other contributors... that kindly sent their patches.</p>
<p>Please report any bugs, or post any suggestions, to &lt;marc@courville.org&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 1998-2003 Marc de Courville &lt;marc@courville.org&gt;. All rights reserved. This program is free software; you can redistribute it and/or modify it under the GNU General Public License (GPL). See http://www.opensource.org/gpl-license.html and http://www.opensource.org/.</p>
