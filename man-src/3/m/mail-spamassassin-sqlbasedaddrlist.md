---
title: "Mail::SpamAssassin::SQLBasedAddrList(3)"
name: "mail-spamassassin-sqlbasedaddrlist"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-spamassassin-sqlbasedaddrlist/"
description: "Mail::SpamAssassin::SQLBasedAddrList – SpamAssassin SQL Based Auto Welcomelist"
---

<p>Mail::SpamAssassin::SQLBasedAddrList – SpamAssassin SQL Based Auto Welcomelist</p> <h2>SYNOPSIS</h2>
<pre><code>    my $factory = Mail::SpamAssassin::SQLBasedAddrList-&gt;new()
    $spamtest-&gt;set_persistent_addr_list_factory ($factory);
  ... call into SpamAssassin classes...</code></pre><p>SpamAssassin will call:</p><pre><code>    my $addrlist = $factory-&gt;new_checker($spamtest);
    $entry = $addrlist-&gt;get_addr_entry ($addr, $origip);
  ...</code></pre><h2>DESCRIPTION</h2>
<p>A SQL based persistent address list implementation.</p>
<p>See &quot;Mail::SpamAssassin::PersistentAddrList&quot; for more information.</p>
<p>Uses DBI::DBD module access to your favorite database (tested with MySQL, SQLite and PostgreSQL) to store user auto-welcomelists.</p>
<p>The default table structure looks like this: CREATE TABLE awl ( <br/> username varchar(100) NOT NULL default '', <br/> email varchar(255) NOT NULL default '', <br/> ip varchar(40) NOT NULL default '', <br/> msgcount int(11) NOT NULL default '0', <br/> totscore float NOT NULL default '0', <br/> signedby varchar(255) NOT NULL default '', <br/> last_hit timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP, <br/> PRIMARY KEY (username,email,signedby,ip) ) TYPE=MyISAM;</p>
<p>Your table definition may change depending on which database driver you choose. There is a config option to override the table name.</p>
<p>This module introduces several new config variables:</p>
<p>user_awl_dsn</p>
<p>user_awl_sql_username</p>
<p>user_awl_sql_password</p>
<p>user_awl_sql_table</p>
<p>user_awl_sql_override_username</p>
<p>see &quot;Mail::SpamAssassin::Conf&quot; for more information.</p> <h3>new</h3>
<p>public class (Mail::SpamAssassin::SQLBasedAddrList) new ()</p>
<p>Description: This method creates a new instance of the SQLBasedAddrList factory and calls the parent's (PersistentAddrList) new method.</p> <h3>new_checker</h3>
<p>public instance (Mail::SpamAssassin::SQLBasedAddrList) new_checker (\% $main)</p>
<p>Description: This method is called to setup a new checker interface and return a blessed copy of itself. Here is where we setup the SQL database connection based on the config values.</p> <h3>get_addr_entry</h3>
<p>public instance (\%) get_addr_entry (String $addr, String $signedby)</p>
<p>Description: This method takes a given $addr and splits it between the email address component and the ip component and performs a lookup in the database. If nothing is found in the database then a blank entry hash is created and returned, otherwise an entry containing the found information is returned. If a with_awl_signer configuration option is enabled only addresses signed by the given signing identity are taken into account, or, if $signedby is undefined (or empty) only unsigned entries are considered.</p>
<p>A key, &quot;exists_p&quot;, is set to 1 if an entry already exists in the database, otherwise it is set to 0.</p> <h3>add_score</h3>
<p>public instance (\%) add_score (\% $entry, Integer $score)</p>
<p>Description: This method adds a given $score to a given $entry. If the entry was marked as not existing in the database then an entry will be inserted, otherwise a simple update will be performed.</p>
<p>NOTE: This code uses a self referential SQL call (ie set foo = foo + 1) which is supported by most modern database backends, but not everything calling itself a SQL database.</p> <h3>remove_entry</h3>
<p>public instance () remove_entry (\% $entry)</p>
<p>Description: This method removes a given $entry from the database. If the ip portion of the entry address is equal to &quot;none&quot; then remove any perl-IP entries for this address as well.</p> <h3>finish</h3>
<p>public instance () finish ()</p>
<p>Description: This method provides the necessary cleanup for the address list.</p> <h3>_unpack_addr</h3>
<p>private instance (String, String) _unpack_addr(string $addr)</p>
<p>Description: This method splits an autowelcomelist address into it's two components, email and ip address.</p>
