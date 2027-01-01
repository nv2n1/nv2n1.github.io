---
title: "Mail::SpamAssassin::Plugin::NeuralNetwork(3)"
name: "mail-spamassassin-plugin-neuralnetwork"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-spamassassin-plugin-neuralnetwork/"
description: "Mail::SpamAssassin::Plugin::NeuralNetwork – check messages using Fast Artificial Neural Network library"
---

<p>Mail::SpamAssassin::Plugin::NeuralNetwork – check messages using Fast Artificial Neural Network library</p> <h2>SYNOPSIS</h2>
<pre><code>  loadplugin Mail::SpamAssassin::Plugin::NeuralNetwork</code></pre><h2>DESCRIPTION</h2>
<p>This plugin checks emails using Neural Network algorithm.</p> <h2>CAVEATS</h2>
<p>The SpamAssassin learning subsystem routes all training through the Bayes scanner infrastructure. As a result, &quot;Mail::SpamAssassin::Plugin::Bayes&quot; must be loaded and &quot;use_bayes 1&quot; must be set for this plugin's training to be triggered.</p>
<dl> 
<dt>use_neuralnetwork (0|1) (default: 1)</dt> 
<dd>Whether to use Neural Network, if it is available.</dd> 
<dt>neuralnetwork_data_dir dirname (default: undef)</dt> 
<dd>Where NeuralNetwork plugin will store its data.</dd> 
<dt>neuralnetwork_min_text_len n (default: 256)</dt> 
<dd>Minimum number of characters of visible text required to run prediction or learning on a message.</dd> 
<dt>neuralnetwork_min_word_len n (default: 4)</dt> 
<dd>Minimum token length considered when building the vocabulary and feature vectors.</dd> 
<dt>neuralnetwork_max_word_len n (default: 24)</dt> 
<dd>Maximum token length considered when building the vocabulary and feature vectors.</dd> 
<dt>neuralnetwork_vocab_cap n (default: 10000)</dt> 
<dd>Maximum number of vocabulary terms to retain; least-frequent terms are pruned when exceeded.</dd> 
<dt>neuralnetwork_cache_ttl n (default: 300)</dt> 
<dd>Time-to-live in seconds for the in-memory vocabulary and model caches Set to 0 to disable caching.</dd> 
<dt>neuralnetwork_min_spam_count n (default: 100)</dt> 
<dd>Minimum number of spam messages in the vocabulary required to enable prediction.</dd> 
<dt>neuralnetwork_min_ham_count n (default: 100)</dt> 
<dd>Minimum number of ham messages in the vocabulary required to enable prediction.</dd> 
<dt>neuralnetwork_spam_threshold f (default: 0.6)</dt> 
<dd>Prediction values above this threshold are considered spam.</dd> 
<dt>neuralnetwork_ham_threshold f (default: 0.4)</dt> 
<dd>Prediction values below this threshold are considered ham.</dd> 
<dt>neuralnetwork_learning_rate f (default: 0.1)</dt> 
<dd>Learning rate used by the underlying FANN network during incremental training.</dd> 
<dt>neuralnetwork_momentum f (default: 0.1)</dt> 
<dd>Momentum used for training updates.</dd> 
<dt>neuralnetwork_train_epochs n (default: 50)</dt> 
<dd>Number of training epochs to perform when learning a single message.</dd> 
<dt>neuralnetwork_train_algorithm FANN_TRAIN_QUICKPROP|FANN_TRAIN_RPROP|FANN_TRAIN_BATCH|FANN_TRAIN_INCREMENTAL (default: FANN_TRAIN_RPROP)</dt> 
<dd>Algorithm used by Fann neural network used when training, might increase speed depending on the data volume.</dd> 
<dt>neuralnetwork_lock_timeout n (default: 10)</dt> 
<dd>Maximum number of seconds to wait for the exclusive training lock before giving up and skipping the learn operation. Set to 0 to wait indefinitely.</dd> 
<dt>neuralnetwork_rprop_delta_max n (default: 0.5)</dt> 
<dd>Delta value to apply to RPROP training replay loop.</dd> 
<dt>neuralnetwork_retrain_interval n (default: 100)</dt> 
<dd>Number of successful learn_message calls between forced full retrains of the neural network from the persisted vocabulary. After each retrain the incrementally-trained network is replaced with the freshly rebuilt one. Set to 0 to disable periodic retraining and keep online learning only.</dd> 
<dt>neuralnetwork_stopwords words (default: &quot;the and for with that this from there their have be not but you your&quot;)</dt> 
<dd>Space-separated list of stopwords to ignore when tokenizing text.</dd> 
<dt>neuralnetwork_autolearn 0|1 (default 0)</dt> 
<dd>When SpamAssassin declares a message a clear spam or ham during the message scan, and launches the auto-learn process, message is autolearned as spam/ham in the same way as during the manual learning. Value 0 at this option disables the auto-learn process for this plugin.</dd> 
<dt>neuralnetwork_autolearn_vocab_only 0|1 (default 0)</dt> 
<dd>When set to 1 and auto-learn is enabled, autolearned messages update the vocabulary and training buffer but skip FANN model training and saving. This avoids slow I/O operations and temporary files during &quot;spamd&quot; processing. The model is rebuilt from the accumulated vocabulary on the next manual &quot;sa-learn&quot; run.</dd> 
<dt>neuralnetwork_dsn (default: none)</dt> 
<dd>The DBI dsn of the database to use. <p>For SQLite, the database will be created automatically if it does not already exist, the supplied path and file must be read/writable by the user running spamassassin or spamd.</p> <p>For MySQL/MariaDB or PostgreSQL, see sql-directory for database table creation clauses.</p> <p>You will need to have the proper DBI module for your database. For example DBD::SQLite, DBD::mysql, DBD::MariaDB or DBD::Pg.</p> <p>Minimum required SQLite version is 3.24.0 (available from DBD::SQLite 1.59_01).</p> <p>Examples:</p>  <pre> neuralnetwork_dsn dbi:SQLite:dbname=/var/lib/spamassassin/NeuralNetwork.db
    </pre> </dd> 
<dt>neuralnetwork_username (default: none)</dt> 
<dd>The username that should be used to connect to the database. Not used for SQLite.</dd> 
<dt>neuralnetwork_password (default: none)</dt> 
<dd>The password that should be used to connect to the database. Not used for SQLite.</dd> 
<dt>neuralnetwork_min_vocab_hits n (default: 10)</dt> 
<dd>Minimum number of tokens in the email that must exist in the vocabulary for prediction to run.</dd>
</dl> <h2>EVAL RULES</h2>
<dl> 
<dt><b>check_neuralnetwork_spam()</b></dt> 
<dd>Body eval rule. Returns true when the neural network prediction score exceeds &quot;neuralnetwork_spam_threshold&quot; (default 0.6).</dd> 
<dt><b>check_neuralnetwork_ham()</b></dt> 
<dd>Body eval rule. Returns true when the neural network prediction score is below &quot;neuralnetwork_ham_threshold&quot; (default 0.4).</dd> 
<dt>check_neuralnetwork(low, high)</dt> 
<dd>Body eval rule accepting two optional floating-point arguments. Returns true when the raw prediction score falls within the inclusive range &quot;[low, high]&quot;. Defaults: &quot;low = 0.0&quot;, &quot;high = 1.0&quot;. <p>Use this rule to define finer-grained confidence tiers.</p>  <pre>  body      NN_CONFIDENT_SPAM  eval:check_neuralnetwork(0.75, 1.0)
  describe  NN_CONFIDENT_SPAM  Email classified as spam with high confidence by Neural Network
  score     NN_CONFIDENT_SPAM  2.0
  body      NN_PROBABLE_SPAM   eval:check_neuralnetwork(0.55, 0.75)
  describe  NN_PROBABLE_SPAM   Email classified as probable spam by Neural Network
  score     NN_PROBABLE_SPAM   1.0
  body      NN_PROBABLE_HAM    eval:check_neuralnetwork(0.0, 0.4)
  describe  NN_PROBABLE_HAM    Email classified as ham by Neural Network
  score     NN_PROBABLE_HAM    -1.0
    </pre> </dd>
</dl>
