---
title: "rulexdb_open(3)"
name: "rulexdb_open"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rulexdb_open/"
description: "rulexdb_open – open or create a rulex database"
---

<p>rulexdb_open – open or create a rulex database</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rulexdb.h&gt;
RULEXDB *rulexdb_open(const char *path, int mode);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>rulexdb_open</b>() function opens the rulex database in the file whose name is the string pointed to by <i>path</i> and allocates and initializes all necessary internal data structures associated with it.</p>
<p>The argument <i>mode</i> specifies a database access mode. It may accept one of the following values:</p>
<dl> 
<dt><b>RULEXDB_SEARCH</b></dt> 
<dd>Open the database only for searching (read only mode).</dd> 
<dt><b>RULEXDB_UPDATE</b></dt> 
<dd>Open existing database for searching and updating (read and write mode).</dd> 
<dt><b>RULEXDB_CREATE</b></dt> 
<dd>Create new database and open it for updating and searching.</dd>
</dl> <h2>DATABASE STRUCTURE</h2>
<p>The rulex database consists of two dictionaries and four sets of rules. The <b>Explicit</b> dictionary contains the words that are described individually and do not imply any information for other forms. This dictionary is looked up first if the search includes this stage. The <b>Implicit</b> dictionary contains words in some basic form. This dictionary is used to construct pronunciation string for various forms of these words. The basic form of a word is guessed according to the rules from the <b>Classifiers</b> and <b>Prefix detectors</b> rulesets. This is the second stage of search process. If these stages do not bring a result or are not performed the rules from the <b>General</b> ruleset are used to guess stressing word. If no one of these rules can be applied than no guessing is made and search process fails.</p>
<p>Externally all the data are represented textually. For the Russian letters the <b>koi8-r</b> character set is used and only lower case is allowed.</p>
<p>Each dictionary record consists of two fields. The first field contains Russian word that serves as a key when searching. Only lowercase Russian letters are allowed here. The second field provides pronunciation string for this word. The pronunciation string is the word itself, but written in such a manner as it should be pronounced. There are three additional symbols allowed in the pronunciation string along with the lowercase Russian letters. The &quot;+&quot; sign can be used to point the stressed letter. It should be placed just after that letter. The &quot;=&quot; sign is used in some cases just in the same manner to point so-called weak stress. The &quot;-&quot; sign can serve as a separator in some complex words. All other symbols are treated as illegal.</p>
<p>There are four rulesets in the database: <b>General</b> rules, <b>Classifiers</b>, <b>Prefix detectors</b> and <b>Correctors</b>. Externally all these rules are represented by records consisting of one or two fields. The first field always contains a regular expression which is matched against the word to make a decision whether this rule can be applied.</p>
<p>The only task of <b>General</b> rules is to guess stress in the words when dictionary lookup fails. The rules are tried sequentially until match or the list exhaustion. If match succeeds then the &quot;+&quot; sign is inserted into the word right after the first subexpression match to point stressing position. <br/> These rules do not contain a second field.</p>
<p>For the <b>Classifiers</b> ruleset each rule is checked one by one until match occurs. Then the part from the beginning of the word through to the end of the first subexpression match is extracted and if a second field is present it is appended to the extracted part as a suffix. The resulting string is treated as a basic form of the word, so it is looked up in the <b>Implicit</b> dictionary. If nothing is found the process continues until the ruleset will be exceeded.</p>
<p>When nothing is found in the database for a word in its original form, <b>Prefix detection</b> rules are applied to it sequentially until match occurs. The matched prefix is stripped and replaced by the replacement string if any. Then the result word is searched in the <b>Implicit</b> dictionary. In the case of success the original prefix is restored in the pronunciation string.</p>
<p>The rules from <b>Correctors</b> ruleset are applied to the pronunciation strings instead of the original words. The second field in these rules specifies a regular replacement string where digits serve as subexpression numbers.</p> <h2>RETURN VALUE</h2>
<p>Upon successful completion <b>rulexdb_open</b>() return a <i>RULEXDB</i> pointer that should be used in other database access functions for referencing the database. Otherwise, NULL is returned.</p> <h2>SEE ALSO</h2>
<p><b>rulexdb_classify</b>(3), <b>rulexdb_close</b>(3), <b>rulexdb_dataset_name</b>(3), <b>rulexdb_discard_dictionary</b>(3), <b>rulexdb_discard_ruleset</b>(3), <b>rulexdb_fetch_rule</b>(3), <b>rulexdb_lexbase</b>(3), <b>rulexdb_load_ruleset</b>(3), <b>rulexdb_remove_item</b>(3), <b>rulexdb_remove_rule</b>(3), <b>rulexdb_remove_this_item</b>(3), <b>rulexdb_retrieve_item</b>(3), <b>rulexdb_search</b>(3), <b>rulexdb_seq</b>(3), <b>rulexdb_subscribe_item</b>(3), <b>rulexdb_subscribe_rule</b>(3)</p> <h2>AUTHOR</h2>
<p>Igor B. Poretsky &lt;poretsky@mlbox.ru&gt;.</p>
