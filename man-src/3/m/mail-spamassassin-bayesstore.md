---
title: "Mail::SpamAssassin::BayesStore(3)"
name: "mail-spamassassin-bayesstore"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-spamassassin-bayesstore/"
description: "Mail::SpamAssassin::BayesStore – Storage Module for default Bayes classifier"
---

<p>Mail::SpamAssassin::BayesStore – Storage Module for default Bayes classifier</p> <h2>DESCRIPTION</h2>
<p>This is the public API for the Bayesian store methods. Any implementation of the storage module for the default Bayes classifier must implement these methods.</p> <h2>METHODS</h2>
<dl> 
<dt>new</dt> 
<dd>public class (Mail::SpamAssassin::BayesStore) new (Mail::SpamAssassin::Plugin::Bayes $bayes) <p>Description: This method creates a new instance of the Mail::SpamAssassin::BayesStore object. You must pass in an instance of the Mail::SpamAssassin::Plugin::Bayes object, which is stashed for use throughout the module.</p> </dd> 
<dt>DB_VERSION</dt> 
<dd>public instance (Integer) DB_VERSION () <p>Description: This method returns the currently supported database version for the implementation.</p> </dd> 
<dt>read_db_configs</dt> 
<dd>public instance () read_db_configs () <p>Description: This method reads any needed config variables from the configuration object and then calls the Mail::SpamAssassin::Plugin::Bayes read_db_configs method.</p> </dd> 
<dt>prefork_init</dt> 
<dd>public instance (Boolean) prefork_init () <p>Description: This optional method is called in the parent process shortly before forking off child processes.</p> </dd> 
<dt>spamd_child_init</dt> 
<dd>public instance (Boolean) spamd_child_init () <p>Description: This optional method is called in a child process shortly after being spawned.</p> </dd> 
<dt>tie_db_readonly</dt> 
<dd>public instance (Boolean) tie_db_readonly () <p>Description: This method opens up the database in readonly mode.</p> </dd> 
<dt>tie_db_writable</dt> 
<dd>public instance (Boolean) tie_db_writable () <p>Description: This method opens up the database in writable mode.</p> <p>Any callers of this methods should ensure that they call <b>untie_db()</b> afterwards.</p> </dd> 
<dt>untie_db</dt> 
<dd>public instance () untie_db () <p>Description: This method unties the database.</p> </dd> 
<dt>calculate_expire_delta</dt> 
<dd>public instance (%) calculate_expire_delta (Integer $newest_atime, <br/> Integer $start, <br/> Integer $max_expire_mult) <p>Description: This method performs a calculation on the data to determine the optimum atime for token expiration.</p> </dd> 
<dt>token_expiration</dt> 
<dd>public instance (Integer, Integer, <br/> Integer, Integer) token_expiration(\% $opts, <br/> Integer $newest_atime, <br/> Integer $newdelta) <p>Description: This method performs the database specific expiration of tokens based on the passed in $newest_atime and $newdelta.</p> </dd> 
<dt>expire_old_tokens</dt> 
<dd>public instance (Boolean) expire_old_tokens (\% hashref) <p>Description: This method expires old tokens from the database.</p> </dd> 
<dt>expire_old_tokens_trapped</dt> 
<dd>public instance (Boolean) expire_old_tokens_trapped (\% $opts) <p>Description: This methods does the actual token expiration.</p> <p>XXX More docs here about the methodology and what not</p> </dd> 
<dt>sync_due</dt> 
<dd>public instance (Boolean) sync_due () <p>Description: This methods determines if a sync is due.</p> </dd> 
<dt>expiry_due</dt> 
<dd>public instance (Boolean) expiry_due () <p>Description: This methods determines if an expire is due.</p> </dd> 
<dt>seen_get</dt> 
<dd>public instance (Char) seen_get (String $msgid) <p>Description: This method retrieves the stored value, if any, for $msgid. The return value is the stored string ('s' for spam and 'h' for ham) or undef if $msgid is not found.</p> </dd> 
<dt>seen_put</dt> 
<dd>public instance (Boolean) seen_put (String $msgid, Char $flag) <p>Description: This method records $msgid as the type given by $flag. $flag is one of two values 's' for spam and 'h' for ham.</p> </dd> 
<dt>seen_delete</dt> 
<dd>public instance (Boolean) seen_delete (String $msgid) <p>Description: This method removes $msgid from storage.</p> </dd> 
<dt>get_storage_variables</dt> 
<dd>public instance (@) get_storage_variables () <p>Description: This method retrieves the various administrative variables used by the Bayes storage implementation.</p> <p>The values returned in the array are in the following order:</p> <p>0: scan count base</p> <p>1: number of spam</p> <p>2: number of ham</p> <p>3: number of tokens in db</p> <p>4: last expire atime</p> <p>5: oldest token in db atime</p> <p>6: db version value</p> <p>7: last journal sync</p> <p>8: last atime delta</p> <p>9: last expire reduction count</p> <p>10: newest token in db atime</p> </dd> 
<dt>dump_db_toks</dt> 
<dd>public instance () dump_db_toks (String $template, String $regex, @ @vars) <p>Description: This method loops over all tokens, computing the probability for the token and then printing it out according to the passed in template.</p> </dd> 
<dt>set_last_expire</dt> 
<dd>public instance (Boolean) _set_last_expire (Integer $time) <p>Description: This method sets the last expire time.</p> </dd> 
<dt>get_running_expire_tok</dt> 
<dd>public instance (Time) get_running_expire_tok () <p>Description: This method determines if an expire is currently running and returns the time the expire started.</p> </dd> 
<dt>set_running_expire_tok</dt> 
<dd>public instance (Time) set_running_expire_tok () <p>Description: This method sets the running expire time to the current time.</p> </dd> 
<dt>remove_running_expire_tok</dt> 
<dd>public instance (Boolean) remove_running_expire_tok () <p>Description: This method removes a currently set running expire time.</p> </dd> 
<dt>tok_get</dt> 
<dd>public instance (Integer, Integer, Time) tok_get (String $token) <p>Description: This method retrieves the specified token ($token) from storage and returns it's spam count, ham count and last access time.</p> </dd> 
<dt>tok_get_all</dt> 
<dd>public instance (\@) tok_get_all (@ @tokens) <p>Description: This method retrieves the specified tokens (@tokens) from storage and returns an array ref of arrays spam count, ham count and last access time.</p> </dd> 
<dt>tok_count_change</dt> 
<dd>public instance (Boolean) tok_count_change (Integer $spam_count, <br/> Integer $ham_count, <br/> String $token, <br/> Time $atime) <p>Description: This method takes a $spam_count and $ham_count and adds it to $token along with updating $tokens atime with $atime.</p> </dd> 
<dt>multi_tok_count_change</dt> 
<dd>public instance (Boolean) multi_tok_count_change (Integer $spam_count, <br/> Integer $ham_count, 				 	 \% $tokens, 					 String $atime) <p>Description: This method takes a $spam_count and $ham_count and adds it to all of the tokens in the $tokens hash ref along with updating each tokens atime with $atime.</p> </dd> 
<dt>nspam_nham_get</dt> 
<dd>public instance (Integer, Integer) nspam_nham_get () <p>Description: This method retrieves the total number of spam and the total number of ham currently under storage.</p> </dd> 
<dt>nspam_nham_change</dt> 
<dd>public instance (Boolean) nspam_nham_change (Integer $num_spam, <br/> Integer $num_ham) <p>Description: This method updates the number of spam and the number of ham in the database.</p> </dd> 
<dt>tok_touch</dt> 
<dd>public instance (Boolean) tok_touch (String $token, <br/> Time $atime) <p>Description: This method updates the given tokens ($token) access time.</p> </dd> 
<dt>tok_touch_all</dt> 
<dd>public instance (Boolean) tok_touch_all (\@ $tokens, <br/> Time $atime) <p>Description: This method does a mass update of the given list of tokens $tokens, if the existing token atime is &lt; $atime.</p> </dd> 
<dt>cleanup</dt> 
<dd>public instance (Boolean) cleanup () <p>Description: This method performs any cleanup necessary before moving onto the next operation.</p> </dd> 
<dt>get_magic_re</dt> 
<dd>public instance get_magic_re (String) <p>Description: This method returns a regexp which indicates a magic token.</p> </dd> 
<dt>sync</dt> 
<dd>public instance (Boolean) sync (\% $opts) <p>Description: This method performs a sync of the database.</p> </dd> 
<dt>perform_upgrade</dt> 
<dd>public instance (Boolean) perform_upgrade (\% $opts) <p>Description: This method is a utility method that performs any necessary upgrades between versions. It should know how to handle previous versions and what needs to happen to upgrade them.</p> <p>A true return value indicates success.</p> </dd> 
<dt>clear_database</dt> 
<dd>public instance (Boolean) clear_database () <p>Description: This method deletes all records for a particular user.</p> <p>Callers should be aware that any errors returned by this method could causes the database to be inconsistent for the given user.</p> </dd> 
<dt>backup_database</dt> 
<dd>public instance (Boolean) backup_database () <p>Description: This method will dump the users database in a machine readable format.</p> </dd> 
<dt>restore_database</dt> 
<dd>public instance (Boolean) restore_database (String $filename, Boolean $showdots) <p>Description: This method restores a database from the given filename, $filename.</p> <p>Callers should be aware that any errors returned by this method could causes the database to be inconsistent for the given user.</p> </dd> 
<dt>db_readable</dt> 
<dd>public instance (Boolean) db_readable () <p>Description: This method returns whether or not the Bayes DB is available in a readable state.</p> </dd> 
<dt>db_writable</dt> 
<dd>public instance (Boolean) db_writable () <p>Description: This method returns whether or not the Bayes DB is available in a writable state.</p> </dd>
</dl>
