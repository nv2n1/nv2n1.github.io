---

title: "sa-learn(1)"
name: "sa-learn"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sa-learn/"
description: "sa-learn – train SpamAssassin's Bayesian classifier"
---

<p>sa-learn – train SpamAssassin's Bayesian classifier</p> <h2>SYNOPSIS</h2>
<p>sa-learn [options] [file]...</p><p>sa-learn [options] --dump [ all | data | magic ]</p><p>Options:</p><pre><code> --ham                 Learn the following messages as ham (non-spam)
 --spam                Learn the following messages as spam
 --forget              Forget the following messages
 --use-ignores         Use bayes_ignore_from and bayes_ignore_to
 --sync                Synchronize the database and the journal if needed
 --force-expire        Force a database sync and expiry run
 --dbpath &lt;path&gt;       Allows commandline override (in bayes_path form)
                       for where to read the Bayes DB from
 --dump [all|data|magic]  Display the contents of the Bayes database
                       Takes optional argument for what to display
  --regexp &lt;re&gt;        For dump only, specifies which tokens to
                       dump based on a regular expression.
 -f file, --folders=file  Read list of files/directories from file
 --dir                 Ignored; historical compatibility
 --file                Ignored; historical compatibility
 --mbox                Input sources are in mbox format
 --mbx                 Input sources are in mbx format
 --max-size &lt;b&gt;        Skip messages larger than b bytes;
                       defaults to 500 KB, 0 implies no limit
 --showdots            Show progress using dots
 --progress            Show progress using progress bar
 --no-sync             Skip synchronizing the database and journal
                       after learning
 -L, --local           Operate locally, no network accesses. Use
                       of this is recommended, see documentation.
 --import              Migrate data from older version/non DB_File
                       based databases
 --clear               Wipe out existing database
 --backup              Backup, to STDOUT, existing database
 --restore &lt;filename&gt;  Restore a database from filename
 -u username, --username=username
                       Override username taken from the runtime
                       environment, used with SQL
 -C path, --configpath=path, --config-file=path
                       Path to standard configuration dir
 -p prefs, --prefspath=file, --prefs-file=file
                       Set user preferences file
 --siteconfigpath=path Path for site configs
                       (default:  /usr/etc/mail/spamassassin)
 --cf='config line'    Additional line of configuration
 -D, --debug [area,...]  Print debugging messages
 -V, --version         Print version
 -h, --help            Print usage message</code></pre><h2>DESCRIPTION</h2>
<p>Given a typical selection of your incoming mail classified as spam or ham (non-spam), this tool will feed each mail to SpamAssassin, allowing it to 'learn' what signs are likely to mean spam, and which are likely to mean ham.</p>
<p>Simply run this command once for each of your mail folders, and it will ''learn'' from the mail therein.</p>
<p>Note that csh-style <i>globbing</i> in the mail folder names is supported; in other words, listing a folder name as &quot;*&quot; will scan every folder that matches. See &quot;Mail::SpamAssassin::ArchiveIterator&quot; for more details.</p>
<p>If you are using mail boxes in format other than maildir you should use the <b>--mbox</b> or <b>--mbx</b> parameters.</p>
<p>Files compressed with gzip/bzip2/xz/lz4/lzip/lzo are uncompressed automatically. See &quot;Mail::SpamAssassin::ArchiveIterator&quot; for more details.</p>
<p>SpamAssassin remembers which mail messages it has learnt already, and will not re-learn those messages again, unless you use the <b>--forget</b> option. Messages learnt as spam will have SpamAssassin markup removed, on the fly.</p>
<p>If you make a mistake and scan a mail as ham when it is spam, or vice versa, simply rerun this command with the correct classification, and the mistake will be corrected. SpamAssassin will automatically 'forget' the previous indications.</p>
<p>Users of &quot;spamd&quot; who wish to perform training remotely, over a network, should investigate the &quot;spamc -L&quot; switch.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--ham</b></dt> 
<dd>Learn the input message(s) in the files following the option as ham. If you have previously learnt any of the messages as spam, SpamAssassin will forget them first, then re-learn them as ham. Alternatively, if you have previously learnt them as ham, it'll skip them this time around. If the messages have already been filtered through SpamAssassin, the learner will ignore any modifications SpamAssassin may have made.</dd> 
<dt><b>--spam</b></dt> 
<dd>Learn the input message(s) in the files following the option as spam. If you have previously learnt any of the messages as ham, SpamAssassin will forget them first, then re-learn them as spam. Alternatively, if you have previously learnt them as spam, it'll skip them this time around. If the messages have already been filtered through SpamAssassin, the learner will ignore any modifications SpamAssassin may havemmade.</dd> 
<dt><b>--folders</b>=<i>filename</i>, <b>-f</b> <i>filename</i></dt> 
<dd>sa-learn will read in the list of folders from the specified file, one folder per line in the file. If the folder is prefixed with &quot;ham:type:&quot; or &quot;spam:type:&quot;, sa-learn will learn that folder appropriately, otherwise the folders will be assumed to be of the type specified by <b>--ham</b> or <b>--spam</b>. <p>&quot;type&quot; above is optional, but is the same as the standard for ArchiveIterator: mbox, mbx, dir, file, or detect (the default if not specified).</p> </dd> 
<dt><b>--mbox</b></dt> 
<dd>sa-learn will read in the file(s) containing the emails to be learned, and will process them in mbox format (one or more emails per file).</dd> 
<dt><b>--mbx</b></dt> 
<dd>sa-learn will read in the file(s) containing the emails to be learned, and will process them in mbx format (one or more emails per file).</dd> 
<dt><b>--use-ignores</b></dt> 
<dd>Don't learn the message if a from address matches configuration file item &quot;bayes_ignore_from&quot; or a to address matches &quot;bayes_ignore_to&quot;. The option might be used when learning from a large file of messages from which the hammy spam messages or spammy ham messages have not been removed.</dd> 
<dt><b>--sync</b></dt> 
<dd>Synchronize the journal and databases. Upon successfully syncing the database with the entries in the journal, the journal file is removed.</dd> 
<dt><b>--force-expire</b></dt> 
<dd>Forces an expiry attempt, regardless of whether it may be necessary or not. Note: This doesn't mean any tokens will actually expire. Please see the EXPIRATION section below. <p>Note: &quot;--force-expire&quot; also causes the journal data to be synchronized into the Bayes databases.</p> </dd> 
<dt><b>--forget</b></dt> 
<dd>Forget the input message(s) in the files following the option as previously learnt.</dd> 
<dt><b>--dbpath</b></dt> 
<dd>Allows a commandline override of the <i>bayes_path</i> configuration option.</dd> 
<dt><b>--dump</b> <i>option</i></dt> 
<dd>Display the contents of the Bayes database. Without an option or with the <i>all</i> option, all magic tokens and data tokens will be displayed. <i>magic</i> will only display magic tokens, and <i>data</i> will only display the data tokens. <p>Can also use the <b>--regexp</b> <i>RE</i> option to specify which tokens to display based on a regular expression.</p> </dd> 
<dt><b>--clear</b></dt> 
<dd>Clear an existing Bayes database by removing all traces of the database. <p>WARNING: This is destructive and should be used with care.</p> </dd> 
<dt><b>--backup</b></dt> 
<dd>Performs a dump of the Bayes database in machine/human readable format. <p>The dump will include token and seen data. It is suitable for input back into the --restore command.</p> </dd> 
<dt><b>--restore</b>=<i>filename</i></dt> 
<dd>Performs a restore of the Bayes database defined by <i>filename</i>. <p>WARNING: This is a destructive operation, previous Bayes data will be wiped out.</p> </dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print help message and exit.</dd> 
<dt><b>-u</b> <i>username</i>, <b>--username</b>=<i>username</i></dt> 
<dd>If specified this username will override the username taken from the runtime environment. You can use this option to specify users in a virtual user configuration when using SQL as the Bayes backend. <p>NOTE: This option will not change to the given <i>username</i>, it will only attempt to act on behalf of that user. Because of this you will need to have proper permissions to be able to change files owned by <i>username</i>. In the case of SQL this generally is not a problem.</p> </dd> 
<dt><b>-C</b> <i>path</i>, <b>--configpath</b>=<i>path</i>, <b>--config-file</b>=<i>path</i></dt> 
<dd>Use the specified path for locating the distributed configuration files. Ignore the default directories (usually &quot;/usr/share/spamassassin&quot; or similar).</dd> 
<dt><b>--siteconfigpath</b>=<i>path</i></dt> 
<dd>Use the specified path for locating site-specific configuration files. Ignore the default directories (usually &quot;/etc/spamassassin&quot; or similar).</dd> 
<dt><b>--cf='config line'</b></dt> 
<dd>Add additional lines of configuration directly from the command-line, parsed after the configuration files are read. Multiple <b>--cf</b> arguments can be used, and each will be considered a separate line of configuration.</dd> 
<dt><b>-p</b> <i>prefs</i>, <b>--prefspath</b>=<i>prefs</i>, <b>--prefs-file</b>=<i>prefs</i></dt> 
<dd>Read user score preferences from <i>prefs</i> (usually &quot;$HOME/.spamassassin/user_prefs&quot;).</dd> 
<dt><b>--progress</b></dt> 
<dd>Prints a progress bar (to STDERR) showing the current progress. In the case where no valid terminal is found this option will behave very much like the --showdots option.</dd> 
<dt><b>-D</b> [<i>area,...</i>], <b>--debug</b> [<i>area,...</i>]</dt> 
<dd>Produce debugging output. If no areas are listed, all debugging information is printed. Diagnostic output can also be enabled for each area individually; <i>area</i> is the area of the code to instrument. For example, to produce diagnostic output on bayes, learn, and dns, use:  <pre>        spamassassin -D bayes,learn,dns
    </pre> <p>Use an empty string (-D '') to indicate no areas when the next item on the command line is a path, to prevent the path from being parsed as an area.</p> <p>For more information about which areas (also known as channels) are available, please see the documentation at:</p>  <pre>        C&lt;https://wiki.apache.org/spamassassin/DebugChannels&gt;
    </pre> <p>Higher priority informational messages that are suitable for logging in normal circumstances are available with an area of &quot;info&quot;.</p> </dd> 
<dt><b>--no-sync</b></dt> 
<dd>Skip the slow synchronization step which normally takes place after changing database entries. If you plan to learn from many folders in a batch, or to learn many individual messages one-by-one, it is faster to use this switch and run &quot;sa-learn --sync&quot; once all the folders have been scanned. <p>Clarification: The state of <i>--no-sync</i> overrides the <i>bayes_learn_to_journal</i> configuration option. If not specified, sa-learn will learn to the database directly. If specified, sa-learn will learn to the journal file.</p> <p>Note: <i>--sync</i> and <i>--no-sync</i> can be specified on the same commandline, which is slightly confusing. In this case, the <i>--no-sync</i> option is ignored since there is no learn operation.</p> </dd> 
<dt><b>-L</b>, <b>--local</b></dt> 
<dd>Do not perform any network accesses while learning details about the mail messages. This should be normally used, as there really isn't anything Bayes can learn from network lookup results. Official SpamAssassin plugins do not currently do any network lookups when learning, but it's possible that third party ones might.</dd> 
<dt><b>--import</b></dt> 
<dd>If you previously used SpamAssassin's Bayesian learner without the &quot;DB_File&quot; module installed, it will have created files in other formats, such as &quot;GDBM_File&quot;, &quot;NDBM_File&quot;, or &quot;SDBM_File&quot;. This switch allows you to migrate that old data into the &quot;DB_File&quot; format. It will overwrite any data currently in the &quot;DB_File&quot;. <p>Can also be used with the <b>--dbpath</b> <i>path</i> option to specify the location of the Bayes files to use.</p> </dd>
</dl> <h2>MIGRATION</h2>
<p>There are now multiple backend storage modules available for storing user's bayesian data. As such you might want to migrate from one backend to another. Here is a simple procedure for migrating from one backend to another.</p>
<p>Note that if you have individual user databases you will have to perform a similar procedure for each one of them.</p>
<dl> 
<dt>sa-learn --sync</dt> 
<dd>This will sync any outstanding journal entries</dd> 
<dt>sa-learn --backup &gt; backup.txt</dt> 
<dd>This will save all your Bayes data to a plain text file.</dd> 
<dt>sa-learn --clear</dt> 
<dd>This is optional, but good to do to clear out the old database.</dd> 
<dt>Repeat!</dt> 
<dd>At this point, if you have multiple databases, you should perform the procedure above for each of them. (i.e. each user's database needs to be backed up before continuing.)</dd> 
<dt>Switch backends</dt> 
<dd>Once you have backed up all databases you can update your configuration for the new database backend. This will involve at least the bayes_store_module config option and may involve some additional config options depending on what is required by the module. (For example, you may need to configure an SQL database.)</dd> 
<dt>sa-learn --restore backup.txt</dt> 
<dd>Again, you need to do this for every database.</dd>
</dl>
<p>If you are migrating to SQL you can make use of the -u <i>username</i> option in sa-learn to populate each user's database. Otherwise, you must run sa-learn as the user who database you are restoring.</p> <h2>INTRODUCTION TO BAYESIAN FILTERING</h2>
<p>(Thanks to Michael Bell for this section!)</p>
<p>For a more lengthy description of how this works, go to http://www.paulgraham.com/ and see &quot;A Plan for Spam&quot;. It's reasonably readable, even if statistics make me break out in hives.</p>
<p>The short semi-inaccurate version: Given training, a spam heuristics engine can take the most &quot;spammy&quot; and &quot;hammy&quot; words and apply probabilistic analysis. Furthermore, once given a basis for the analysis, the engine can continue to learn iteratively by applying both the non-Bayesian and Bayesian rulesets together to create evolving &quot;intelligence&quot;.</p>
<p>SpamAssassin 2.50 and later supports Bayesian spam analysis, in the form of the BAYES rules. This is a new feature, quite powerful, and is disabled until enough messages have been learnt.</p>
<p>The pros of Bayesian spam analysis:</p>
<dl> 
<dt>Can greatly reduce false positives and false negatives.</dt> 
<dd>It learns from your mail, so it is tailored to your unique e-mail flow.</dd> 
<dt>Once it starts learning, it can continue to learn from SpamAssassin and improve over time.</dt> 

</dl>
<p>And the cons:</p>
<dl> 
<dt>A decent number of messages are required before results are useful for ham/spam determination.</dt> 
 
<dt>It's hard to explain why a message is or isn't marked as spam.</dt> 
<dd>i.e.: a straightforward rule, that matches, say, &quot;VIAGRA&quot; is easy to understand. If it generates a false positive or false negative, it is fairly easy to understand why. <p>With Bayesian analysis, it's all probabilities - &quot;because the past says it is likely as this falls into a probabilistic distribution common to past spam in your systems&quot;. Tell that to your users! Tell that to the client when he asks &quot;what can I do to change this&quot;. (By the way, the answer in this case is &quot;use welcomelisting&quot;.)</p> </dd> 
<dt>It will take disk space and memory.</dt> 
<dd>The databases it maintains take quite a lot of resources to store and use.</dd>
</dl> <h2>GETTING STARTED</h2>
<p>Still interested? Ok, here's the guidelines for getting this working.</p>
<p>First a high-level overview:</p>
<dl> 
<dt>Build a significant sample of both ham and spam.</dt> 
<dd>I suggest several thousand of each, placed in SPAM and HAM directories or mailboxes. Yes, you MUST hand-sort this - otherwise the results won't be much better than SpamAssassin on its own. Verify the spamminess/haminess of EVERY message. You're urged to avoid using a publicly available corpus (sample) - this must be taken from YOUR mail server, if it is to be statistically useful. Otherwise, the results may be pretty skewed.</dd> 
<dt>Use this tool to teach SpamAssassin about these samples, like so:</dt> 
<dd> <pre>        sa-learn --spam /path/to/spam/folder
        sa-learn --ham /path/to/ham/folder
        sa-learn --ham hampath1 hampath2 --spam spampath1 spampath2
        ...
    </pre> <p>Let SpamAssassin proceed, learning stuff. When it finds ham and spam it will add the &quot;interesting tokens&quot; to the database.</p> </dd> 
<dt>If you need SpamAssassin to forget about specific messages, use the <b>--forget</b> option.</dt> 
<dd>This can be applied to either ham or spam that has run through the <b>sa-learn</b> processes. It's a bit of a hammer, really, lowering the weighting of the specific tokens in that message (only if that message has been processed before).</dd> 
<dt>Learning from single messages uses a command like this:</dt> 
<dd> <pre>        sa-learn --ham --no-sync mailmessage
    </pre> <p>This is handy for binding to a key in your mail user agent. It's very fast, as all the time-consuming stuff is deferred until you run with the &quot;--sync&quot; option.</p> </dd> 
<dt>Autolearning is enabled by default</dt> 
<dd>If you don't have a corpus of mail saved to learn, you can let SpamAssassin automatically learn the mail that you receive. If you are autolearning from scratch, the amount of mail you receive will determine how long until the BAYES_* rules are activated.</dd>
</dl> <h2>EFFECTIVE TRAINING</h2>
<p>Learning filters require training to be effective. If you don't train them, they won't work. In addition, you need to train them with new messages regularly to keep them up-to-date, or their data will become stale and impact accuracy.</p>
<p>You need to train with both spam <i>and</i> ham mails. One type of mail alone will not have any effect.</p>
<p>Note that if your mail folders contain things like forwarded spam, discussions of spam-catching rules, etc., this will cause trouble. You should avoid scanning those messages if possible. (An easy way to do this is to move them aside, into a folder which is not scanned.)</p>
<p>If the messages you are learning from have already been filtered through SpamAssassin, the learner will compensate for this. In effect, it learns what each message would look like if you had run &quot;spamassassin -d&quot; over it in advance.</p>
<p>Another thing to be aware of, is that typically you should aim to train with at least 1000 messages of spam, and 1000 ham messages, if possible. More is better, but anything over about 5000 messages does not improve accuracy significantly in our tests.</p>
<p>Be careful that you train from the same source -- for example, if you train on old spam, but new ham mail, then the classifier will think that a mail with an old date stamp is likely to be spam.</p>
<p>It's also worth noting that training with a very small quantity of ham, will produce atrocious results. You should aim to train with at least the same amount (or more if possible!) of ham data than spam.</p>
<p>On an on-going basis, it is best to keep training the filter to make sure it has fresh data to work from. There are various ways to do this:</p>
<dl> 
<dt>1. Supervised learning</dt> 
<dd>This means keeping a copy of all or most of your mail, separated into spam and ham piles, and periodically re-training using those. It produces the best results, but requires more work from you, the user. <p>(An easy way to do this, by the way, is to create a new folder for 'deleted' messages, and instead of deleting them from other folders, simply move them in there instead. Then keep all spam in a separate folder and never delete it. As long as you remember to move misclassified mails into the correct folder set, it is easy enough to keep up to date.)</p> </dd> 
<dt>2. Unsupervised learning from Bayesian classification</dt> 
<dd>Another way to train is to chain the results of the Bayesian classifier back into the training, so it reinforces its own decisions. This is only safe if you then retrain it based on any errors you discover. <p>SpamAssassin does not support this method, due to experimental results which strongly indicate that it does not work well, and since Bayes is only one part of the resulting score presented to the user (while Bayes may have made the wrong decision about a mail, it may have been overridden by another system).</p> </dd> 
<dt>3. Unsupervised learning from SpamAssassin rules</dt> 
<dd>Also called 'auto-learning' in SpamAssassin. Based on statistical analysis of the SpamAssassin success rates, we can automatically train the Bayesian database with a certain degree of confidence that our training data is accurate. <p>It should be supplemented with some supervised training in addition, if possible.</p> <p>This is the default, but can be turned off by setting the SpamAssassin configuration parameter &quot;bayes_auto_learn&quot; to 0.</p> </dd> 
<dt>4. Mistake-based training</dt> 
<dd>This means training on a small number of mails, then only training on messages that SpamAssassin classifies incorrectly. This works, but it takes longer to get it right than a full training session would.</dd>
</dl> <h2>FILES</h2>
<p><b>sa-learn</b> and the other parts of SpamAssassin's Bayesian learner, use a set of persistent database files to store the learnt tokens, as follows.</p>
<dl> 
<dt>bayes_toks</dt> 
<dd>The database of tokens, containing the tokens learnt, their count of occurrences in ham and spam, and the timestamp when the token was last seen in a message. <p>This database also contains some 'magic' tokens, as follows: the version number of the database, the number of ham and spam messages learnt, the number of tokens in the database, and timestamps of: the last journal sync, the last expiry run, the last expiry token reduction count, the last expiry timestamp delta, the oldest token timestamp in the database, and the newest token timestamp in the database.</p> <p>This is a database file, using &quot;DB_File&quot;. The database 'version number' is 0 for databases from 2.5x, 1 for databases from certain 2.6x development releases, 2 for 2.6x, and 3 for 3.0 and later releases.</p> </dd> 
<dt>bayes_seen</dt> 
<dd>A map of Message-Id and some data from headers and body to what that message was learnt as. This is used so that SpamAssassin can avoid re-learning a message it has already seen, and so it can reverse the training if you later decide that message was learnt incorrectly. <p>This is a database file, using &quot;DB_File&quot;.</p> </dd> 
<dt>bayes_journal</dt> 
<dd>While SpamAssassin is scanning mails, it needs to track which tokens it uses in its calculations. To avoid the contention of having each SpamAssassin process attempting to gain write access to the Bayes DB, the token timestamps are written to a 'journal' file which will later (either automatically or via &quot;sa-learn --sync&quot;) be used to synchronize the Bayes DB. <p>Also, through the use of &quot;bayes_learn_to_journal&quot;, or when using the &quot;--no-sync&quot; option with sa-learn, the actual learning data will take be placed into the journal for later synchronization. This is typically useful for high-traffic sites to avoid the same contention as stated above.</p> </dd>
</dl> <h2>EXPIRATION</h2>
<p>Since SpamAssassin can auto-learn messages, the Bayes database files could increase perpetually until they fill your disk. To control this, SpamAssassin performs journal synchronization and bayes expiration periodically when certain criteria (listed below) are met.</p>
<p>SpamAssassin can sync the journal and expire the DB tokens either manually or opportunistically. A journal sync is due if <i>--sync</i> is passed to sa-learn (manual), or if the following is true (opportunistic):</p>
<dl> 
<dt>- bayes_journal_max_size does not equal 0 (means don't sync)</dt> 
 
<dt>- the journal file exists</dt> 

</dl>
<p>and either:</p>
<dl> 
<dt>- the journal file has a size greater than bayes_journal_max_size</dt> 

</dl>
<p>or</p>
<dl> 
<dt>- a journal sync has previously occurred, and at least 1 day has passed since that sync</dt> 

</dl>
<p>Expiry is due if <i>--force-expire</i> is passed to sa-learn (manual), or if all of the following are true (opportunistic):</p>
<dl> 
<dt>- the last expire was attempted at least 12hrs ago</dt> 
 
<dt>- bayes_auto_expire does not equal 0</dt> 
 
<dt>- the number of tokens in the DB is &gt; 100,000</dt> 
 
<dt>- the number of tokens in the DB is &gt; bayes_expiry_max_db_size</dt> 
 
<dt>- there is at least a 12 hr difference between the oldest and newest token atimes</dt> 

</dl> <h3>EXPIRE LOGIC</h3>
<p>If either the manual or opportunistic method causes an expire run to start, here is the logic that is used:</p>
<dl> 
<dt>- figure out how many tokens to keep. take the larger of either bayes_expiry_max_db_size * 75% or 100,000 tokens. therefore, the goal reduction is number of tokens - number of tokens to keep.</dt> 
 
<dt>- if the reduction number is &lt; 1000 tokens, abort (not worth the effort).</dt> 
 
<dt>- if an expire has been done before, guesstimate the new atime delta based on the old atime delta. (new_atime_delta = old_atime_delta * old_reduction_count / goal)</dt> 
 
<dt>- if no expire has been done before, or the last expire looks &quot;weird&quot;, do an estimation pass. The definition of &quot;weird&quot; is:</dt> 

</dl> <dl> 
<dt>- last expire over 30 days ago</dt> 
 
<dt>- last atime delta was &lt; 12 hrs</dt> 
 
<dt>- last reduction count was &lt; 1000 tokens</dt> 
 
<dt>- estimated new atime delta is &lt; 12 hrs</dt> 
 
<dt>- the difference between the last reduction count and the goal reduction count is &gt; 50%</dt> 

</dl>  <h3>ESTIMATION PASS LOGIC</h3>
<p>Go through each of the DB's tokens. Starting at 12hrs, calculate whether or not the token would be expired (based on the difference between the token's atime and the db's newest token atime) and keep the count. Work out from 12hrs exponentially by powers of 2. ie: 12hrs * 1, 12hrs * 2, 12hrs * 4, 12hrs * 8, and so on, up to 12hrs * 512 (6144hrs, or 256 days).</p>
<p>The larger the delta, the smaller the number of tokens that will be expired. Conversely, the number of tokens goes up as the delta gets smaller. So starting at the largest atime delta, figure out which delta will expire the most tokens without going above the goal expiration count. Use this to choose the atime delta to use, unless one of the following occurs:</p>
<dl> 
<dt>- the largest atime (smallest reduction count) would expire too many tokens. this means the learned tokens are mostly old and there needs to be new tokens learned before an expire can occur.</dt> 
 
<dt>- all of the atime choices result in 0 tokens being removed. this means the tokens are all newer than 12 hours and there needs to be new tokens learned before an expire can occur.</dt> 
 
<dt>- the number of tokens that would be removed is &lt; 1000. the benefit isn't worth the effort. more tokens need to be learned.</dt> 

</dl>
<p>If the expire run gets past this point, it will continue to the end. A new DB is created since the majority of DB libraries don't shrink the DB file when tokens are removed. So we do the &quot;create new, migrate old to new, remove old, rename new&quot; shuffle.</p> <h3>EXPIRY RELATED CONFIGURATION SETTINGS</h3>
<dl> 
<dt>&quot;bayes_auto_expire&quot; is used to specify whether or not SpamAssassin ought to opportunistically attempt to expire the Bayes database. The default is 1 (yes).</dt> 
 
<dt>&quot;bayes_expiry_max_db_size&quot; specifies both the auto-expire token count point, as well as the resulting number of tokens after expiry as described above. The default value is 150,000, which is roughly equivalent to a 6Mb database file if you're using DB_File.</dt> 
 
<dt>&quot;bayes_journal_max_size&quot; specifies how large the Bayes journal will grow before it is opportunistically synced. The default value is 102400.</dt> 

</dl> <h2>INSTALLATION</h2>
<p>The <b>sa-learn</b> command is part of the <b>Mail::SpamAssassin</b> Perl module. Install this as a normal Perl module, using &quot;perl -MCPAN -e shell&quot;, or by hand.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-spamassassin/">spamassassin</a></b>(1) <b><a href="/docs/linux/man/1-spamc/">spamc</a></b>(1) <b>Mail::SpamAssassin</b>(3) <b>Mail::SpamAssassin::ArchiveIterator</b>(3)</p>
<p>&lt;http://www.paulgraham.com/&gt; Paul Graham's &quot;A Plan For Spam&quot; paper</p>
<p>&lt;http://www.linuxjournal.com/article/6467&gt; Gary Robinson's f(x) and combining algorithms, as used in SpamAssassin</p>
<p>&lt;http://web.archive.org/web/20120512230723/http://www.bgl.nu/~glouis/bogofilter/&gt; 'Training on error' page. A discussion of various Bayes training regimes, including 'train on error' and unsupervised training.</p> <h2>PREREQUISITES</h2>
<p>&quot;Mail::SpamAssassin&quot;</p> <h2>AUTHORS</h2>
<p>The SpamAssassin(tm) Project &lt;https://spamassassin.apache.org/&gt;</p>
