---
title: "Mail::SpamAssassin::BayesStore::BDB(3)"
name: "mail-spamassassin-bayesstore-bdb"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-spamassassin-bayesstore-bdb/"
description: "Mail::SpamAssassin::BayesStore::BDB – BerkeleyDB Bayesian Storage Module Implementation"
---

<p>Mail::SpamAssassin::BayesStore::BDB – BerkeleyDB Bayesian Storage Module Implementation</p> <h2>DESCRIPTION</h2>
<p>This module implements a BDB based bayesian storage module.</p> <h2>METHODS</h2> <h3>new</h3>
<p>public class (Mail::SpamAssassin::BayesStore::SQL) new (Mail::Spamassassin::Plugin::Bayes $bayes)</p>
<p>Description: This methods creates a new instance of the Mail::SpamAssassin::BayesStore::BDB object. It expects to be passed an instance of the Mail::SpamAssassin:Bayes object which is passed into the Mail::SpamAssassin::BayesStore parent object.</p> <h3>tie_db_readonly</h3>
<p>public instance (Boolean) tie_db_readonly ();</p>
<p>Description: This method ensures that the database connection is properly setup and working.</p> <h3>tie_db_writable</h3>
<p>public instance (Boolean) tie_db_writable ()</p>
<p>Description: This method ensures that the database connection is properly setup and working. If necessary it will initialize the database so that they can begin using the database immediately.</p> <h3>_open_db</h3>
<p>private instance (Boolean) _open_db (Boolean $writable)</p>
<p>Description: This method ensures that the database connection is properly setup and working. It will initialize a users bayes variables so that they can begin using the database immediately.</p> <h3>untie_db</h3>
<p>public instance () untie_db ()</p>
<p>Description: Closes any open db handles. You can safely call this at any time.</p> <h3>calculate_expire_delta</h3>
<p>public instance (%) calculate_expire_delta ( <br/> Integer $newest_atime, Integer $start, Integer $max_expire_mult)</p>
<p>Description: This method performs a calculation on the data to determine the optimum atime for token expiration.</p> <h3>token_expiration</h3>
<p>public instance (Integer, Integer, <br/> Integer, Integer) token_expiration (\% $opts, <br/> Integer $newdelta, <br/> @ @vars)</p>
<p>Description: This method performs the database specific expiration of tokens based on the passed in $newdelta and @vars.</p> <h3>sync_due</h3>
<p>public instance (Boolean) sync_due ()</p>
<p>Description: This method determines if a database sync is currently required.</p>
<p>Unused for BDB implementation.</p> <h3>seen_get</h3>
<p>public instance (String) seen_get (string $msgid)</p>
<p>Description: This method retrieves the stored value, if any, for $msgid. The return value is the stored string ('s' for spam and 'h' for ham) or undef if $msgid is not found.</p> <h3>seen_put</h3>
<p>public (Boolean) seen_put (string $msgid, char $flag)</p>
<p>Description: This method records $msgid as the type given by $flag. $flag is one of two values 's' for spam and 'h' for ham.</p> <h3>seen_delete</h3>
<p>public instance (Boolean) seen_delete (string $msgid)</p>
<p>Description: This method removes $msgid from the database.</p> <h3>get_storage_variables</h3>
<p>public instance (@) get_storage_variables ()</p>
<p>Description: This method retrieves the various administrative variables used by the Bayes process and database.</p>
<p>The values returned in the array are in the following order:</p>
<p>0: scan count base</p>
<p>1: number of spam</p>
<p>2: number of ham</p>
<p>3: number of tokens in db</p>
<p>4: last expire atime</p>
<p>5: oldest token in db atime</p>
<p>6: db version value</p>
<p>7: last journal sync</p>
<p>8: last atime delta</p>
<p>9: last expire reduction count</p>
<p>10: newest token in db atime</p> <h3>dump_tokens</h3>
<p>public instance () dump_tokens (String $template, String $regex, Array @vars)</p>
<p>Description: This method loops over all tokens, computing the probability for the token and then printing it out according to the passed in token.</p> <h3>set_last_expire</h3>
<p>public instance (Boolean) set_last_expire (Integer $time)</p>
<p>Description: This method sets the last expire time.</p> <h3>get_running_expire_tok</h3>
<p>public instance (String $time) get_running_expire_tok ()</p>
<p>Description: This method determines if an expire is currently running and returns the last time set.</p>
<p>There can be multiple times, so we just pull the greatest (most recent) value.</p> <h3>set_running_expire_tok</h3>
<p>public instance (String $time) set_running_expire_tok ()</p>
<p>Description: This method sets the time that an expire starts running.</p> <h3>remove_running_expire_tok</h3>
<p>public instance (Boolean) remove_running_expire_tok ()</p>
<p>Description: This method removes the row in the database that indicates that and expire is currently running.</p> <h3>tok_get</h3>
<p>public instance (Integer, Integer, Integer) tok_get (String $token)</p>
<p>Description: This method retrieves a specified token ($token) from the database and returns its spam_count, ham_count and last access time.</p> <h3>tok_get_all</h3>
<p>public instance (\@) tok_get (@ $tokens)</p>
<p>Description: This method retrieves the specified tokens ($tokens) from storage and returns an array ref of arrays spam count, ham count and last access time.</p> <h3>tok_count_change</h3>
<p>public instance (Boolean) tok_count_change ( <br/> Integer $dspam, Integer $dham, String $token, String $newatime)</p>
<p>Description: This method takes a $spam_count and $ham_count and adds it to $tok along with updating $toks atime with $atime.</p> <h3>multi_tok_count_change</h3>
<p>public instance (Boolean) multi_tok_count_change ( <br/> Integer $dspam, Integer $dham, \% $tokens, String $newatime)</p>
<p>Description: This method takes a $dspam and $dham and adds it to all of the tokens in the $tokens hash ref along with updating each tokens atime with $atime.</p> <h3>nspam_nham_get</h3>
<p>public instance ($spam_count, $ham_count) nspam_nham_get ()</p>
<p>Description: This method retrieves the total number of spam and the total number of ham learned.</p> <h3>nspam_nham_change</h3>
<p>public instance (Boolean) nspam_nham_change (Integer $num_spam, <br/> Integer $num_ham)</p>
<p>Description: This method updates the number of spam and the number of ham in the database.</p> <h3>tok_touch</h3>
<p>public instance (Boolean) tok_touch (String $token, <br/> String $atime)</p>
<p>Description: This method updates the given tokens ($token) atime.</p>
<p>The assumption is that the token already exists in the database.</p>
<p>We will never update to an older atime</p> <h3>tok_touch_all</h3>
<p>public instance (Boolean) tok_touch (\@ $tokens <br/> String $atime)</p>
<p>Description: This method does a mass update of the given list of tokens $tokens, if the existing token atime is &lt; $atime.</p>
<p>The assumption is that the tokens already exist in the database.</p>
<p>We should never be touching more than N_SIGNIFICANT_TOKENS, so we can make some assumptions about how to handle the data (ie no need to batch like we do in tok_get_all)</p> <h3>cleanup</h3>
<p>public instance (Boolean) cleanup ()</p>
<p>Description: This method performs any cleanup necessary before moving onto the next operation.</p> <h3>get_magic_re</h3>
<p>public instance (String) get_magic_re ()</p>
<p>Description: This method returns a regexp which indicates a magic token.</p>
<p>Unused in BDB implementation.</p> <h3>sync</h3>
<p>public instance (Boolean) sync (\% $opts)</p>
<p>Description: This method performs a sync of the database</p> <h3>perform_upgrade</h3>
<p>public instance (Boolean) perform_upgrade (\% $opts);</p>
<p>Description: Performs an upgrade of the database from one version to another, not currently used in this implementation.</p> <h3>clear_database</h3>
<p>public instance (Boolean) clear_database ()</p>
<p>Description: This method deletes all records for a particular user.</p>
<p>Callers should be aware that any errors returned by this method could causes the database to be inconsistent for the given user.</p> <h3>backup_database</h3>
<p>public instance (Boolean) backup_database ()</p>
<p>Description: This method will dump the users database in a machine readable format.</p> <h3>restore_database</h3>
<p>public instance (Boolean) restore_database (String $filename, Boolean $showdots)</p>
<p>Description: This method restores a database from the given filename, $filename.</p>
<p>Callers should be aware that any errors returned by this method could causes the database to be inconsistent for the given user.</p> <h3>db_readable</h3>
<p>public instance (Boolean) <b>db_readable()</b></p>
<p>Description: This method returns a boolean value indicating if the database is in a readable state.</p> <h3>db_writable</h3>
<p>public instance (Boolean) <b>db_writable()</b></p>
<p>Description: This method returns a boolean value indicating if the database is in a writable state.</p> <h3>_extract_atime</h3>
<p>private instance () _extract_atime (String $token, <br/> String $value, <br/> String $index)</p>
<p>Description: This method ensures that the database connection is properly setup and working. If appropriate it will initialize a users bayes variables so that they can begin using the database immediately.</p> <h3>_put_token</h3>
<p>FIXME: This is rarely a good interface, because of the churn that will often happen in the &quot;magic&quot; tokens. Open-code this stuff in the presence of loops.</p>
