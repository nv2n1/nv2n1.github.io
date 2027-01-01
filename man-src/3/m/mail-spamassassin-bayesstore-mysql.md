---
title: "Mail::SpamAssassin::BayesStore::MySQL(3)"
name: "mail-spamassassin-bayesstore-mysql"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-spamassassin-bayesstore-mysql/"
description: "Mail::SpamAssassin::BayesStore::MySQL – MySQL Specific Bayesian Storage Module Implementation"
---

<p>Mail::SpamAssassin::BayesStore::MySQL – MySQL Specific Bayesian Storage Module Implementation</p> <h2>DESCRIPTION</h2>
<p>This module implements a MySQL specific based bayesian storage module. It requires that you are running at least version 4.1 of MySQL, if you are running a version of MySQL &lt; 4.1 then several aspects of this module will fail and possibly corrupt your bayes database data.</p>
<p>In addition, this module will support rollback on error, if you are using the InnoDB database table type in MySQL. For more information please review the instructions in sql/README.bayes.</p>
<p>This module is also compatible with MariaDB and DBD::MariaDB can be used instead of DBD::mysql driver.</p> <h2>METHODS</h2> <h3>token_expiration</h3>
<p>public instance (Integer, Integer, <br/> Integer, Integer) token_expiration(\% $opts, <br/> Integer $newdelta, <br/> @ @vars)</p>
<p>Description: This method performs the database specific expiration of tokens based on the passed in $newdelta and @vars.</p> <h3>seen_put</h3>
<p>public (Boolean) seen_put (string $msgid, char $flag)</p>
<p>Description: This method records $msgid as the type given by $flag. $flag is one of two values 's' for spam and 'h' for ham.</p> <h3>seen_delete</h3>
<p>public instance (Boolean) seen_delete (string $msgid)</p>
<p>Description: This method removes $msgid from the database.</p> <h3>set_last_expire</h3>
<p>public instance (Boolean) set_last_expire (Integer $time)</p>
<p>Description: This method sets the last expire time.</p> <h3>set_running_expire_tok</h3>
<p>public instance (String $time) set_running_expire_tok ()</p>
<p>Description: This method sets the time that an expire starts running.</p> <h3>remove_running_expire_tok</h3>
<p>public instance (Boolean) remove_running_expire_tok ()</p>
<p>Description: This method removes the row in the database that indicates that and expire is currently running.</p> <h3>tok_get</h3>
<p>public instance (Integer, Integer, Integer) tok_get (String $token)</p>
<p>Description: This method retrieves a specified token ($token) from the database and returns it's spam_count, ham_count and last access time.</p> <h3>tok_get_all</h3>
<p>public instance (\@) tok_get (@ $tokens)</p>
<p>Description: This method retrieves the specified tokens ($tokens) from storage and returns an array ref of arrays spam count, ham count and last access time.</p> <h3>nspam_nham_change</h3>
<p>public instance (Boolean) nspam_nham_change (Integer $num_spam, <br/> Integer $num_ham)</p>
<p>Description: This method updates the number of spam and the number of ham in the database.</p> <h3>tok_touch</h3>
<p>public instance (Boolean) tok_touch (String $token, <br/> String $atime)</p>
<p>Description: This method updates the given tokens ($token) atime.</p>
<p>The assumption is that the token already exists in the database.</p> <h3>tok_touch_all</h3>
<p>public instance (Boolean) tok_touch (\@ $tokens <br/> String $atime)</p>
<p>Description: This method does a mass update of the given list of tokens $tokens, if the existing token atime is &lt; $atime.</p>
<p>The assumption is that the tokens already exist in the database.</p>
<p>We should never be touching more than N_SIGNIFICANT_TOKENS, so we can make some assumptions about how to handle the data (ie no need to batch like we do in tok_get_all)</p> <h3>cleanup</h3>
<p>public instance (Boolean) cleanup ()</p>
<p>Description: This method performs any cleanup necessary before moving onto the next operation.</p> <h3>clear_database</h3>
<p>public instance (Boolean) clear_database ()</p>
<p>Description: This method deletes all records for a particular user.</p>
<p>Callers should be aware that any errors returned by this method could causes the database to be inconsistent for the given user.</p> <h2>Private Methods</h2> <h3>_connect_db</h3>
<p>private instance (Boolean) _connect_db ()</p>
<p>Description: This method connects to the SQL database.</p> <h3>_initialize_db</h3>
<p>private instance (Boolean) _initialize_db ()</p>
<p>Description: This method will check to see if a user has had their bayes variables initialized. If not then it will perform this initialization.</p> <h3>_put_token</h3>
<p>private instance (Boolean) _put_token (string $token, <br/> integer $spam_count, <br/> integer $ham_count, 				 string $atime)</p>
<p>Description: This method performs the work of either inserting or updating a token in the database.</p> <h3>_put_tokens</h3>
<p>private instance (Boolean) _put_tokens (\% $tokens, <br/> integer $spam_count, <br/> integer $ham_count, 			 	 string $atime)</p>
<p>Description: This method performs the work of either inserting or updating tokens in the database.</p> <h3>_token_select_string</h3>
<p>private instance (String) _token_select_string</p>
<p>Description: This method returns the string to be used in SELECT statements to represent the token column.</p>
<p>The default is to use the RPAD function to pad the token out to 5 characters.</p>
