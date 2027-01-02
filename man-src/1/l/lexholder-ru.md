---
title: "lexholder-ru(1)"
name: "lexholder-ru"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lexholder-ru/"
description: "lexholder-ru – rulex database holding utility"
---

<p>lexholder-ru – rulex database holding utility</p> <h2>SYNOPSIS</h2>
<pre><code>lexholder-ru [options] &lt;db_path&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>lexholder-ru</b> is a small utility intended for use from the command line or shell-scripts. It allows one to construct, test, manage and query lexical database as well as extract its content in textual form.</p>
<p>This database is primarily intended for use along with the Russian TTS engine <b>ru_tts</b> to provide stressing and pronunciation information for the Russian words.</p>
<p>When filling and updating the database, new records are read from the standard input. When extracting data from the database, The result is printed to the standard output. This behaviour can be changed by the <b>-f</b> switch.</p> <h2>OPTIONS</h2>
<p>All options recognized in the command line are described below. For more convenience they are arranged into several groups by its functionality.</p>
<p>The first group consists of options specifying an action to be done. These options are mutually exclusive. We can do only one action per invocation. If no action is specified, the program reads its standard input (or a file specified by <b>-f</b> option) and stores its content in the database. Here are the other actions:</p>
<dl> 
<dt><b>-h</b></dt> 
<dd>Print summary of options and exit. This option discards all other command line specifications. It is the only case when the database path is not required.</dd> 
<dt><b>-l</b></dt> 
<dd>List database content in textual form. This action requires the dataset to be specified explicitly by one of the <b>-X</b>, <b>-M</b>, <b>-G</b>, <b>-L</b>, <b>-P</b> or <b>-C</b> options.</dd> 
<dt><b>-s &lt;key&gt;</b></dt> 
<dd>Search specified key in the lexical database. If the word is found program exits successfully and outputs its pronunciation string, <br/> otherwise prints the lowercased original word and exits with non-zero exit code. This action is affected by the search mode options described below. If the <b>-q</b> switch is specified in the command line, nothing will be printed on the standard output, but return code still can be used to find out whether the word was found or not.</dd> 
<dt><b>-b &lt;key&gt;</b></dt> 
<dd>Treat specified word as an implicit form and discover basic forms (if any) which could be used in the <b>Implicit</b> dictionary. If quiet mode is not in use then all possible basic forms for the word will be printed to the standard output (or to the file specified by the <b>-f</b> option) along with the numbers of corresponding <b>Classifiers</b>. Program exits successfully if it can suggest some basic forms for specified word and returns a non-zero exit code otherwise. In quiet mode nothing will be printed on the standard output, but the exit code still can be used to make a decision concerning the operation result.</dd> 
<dt><b>-t &lt;dictionary_file&gt;</b></dt> 
<dd>Test the database against specified dictionary. Test dictionary file is read line by line. Each line is treated as a record consisting of two fields separated by space. The first field represents a key word and the second one gives its pronunciation string. If this pronunciation string differs from the one obtained from the database, then this record is printed to the standard output or written to the file specified by <b>-f</b> option. Specifying &quot;-&quot; as test dictionary file name causes the testing records to be read from the standard input. This action is affected by the search mode options described below.</dd> 
<dt><b>-d &lt;key&gt;</b></dt> 
<dd>Delete record for specified key. This action requires the dataset to be specified explicitly by one of the <b>-X</b>, <b>-M</b>, <b>-G</b>, <b>-L</b>, <b>-P</b> or <b>-C</b> options. For rules its number in the ruleset is used as a key.</dd> 
<dt><b>-D</b></dt> 
<dd>Discard the dataset. The dataset must be chosen by one of the <b>-X</b>, <b>-M</b>, <b>-G</b>, <b>-L</b>, <b>-P</b> or <b>-C</b> options.</dd> 
<dt><b>-c</b></dt> 
<dd>Clean the database removing redundant entries from dictionaries. By default all records that surely do not affect any search result are removed. These are the entries of the <b>Implicit</b> dictionary that do not represent any lexical base and the entries of the <b>Explicit</b> dictionary that in fact duplicate the result of usual lookup process. If one of the <b>-X</b> or <b>-M</b> options is specified as well, then only that chosen dictionary will be cleaned. If the <b>Implicit</b> dictionary is chosen, the extensive cleanup is performed for it, that can drop some useful records. Be careful.</dd>
</dl>
<p>The next group of options is responsible for choosing the dataset. These options are mutually exclusive and affect deletion, insertion and listing operations. For listing and deletion the dataset must be specified explicitly. If no one of these options is mentioned when inserting new data, an appropriate dataset will be chosen according to the input data. Only lexical data can be inserted in such a manner. For rules target dataset must be specified explicitly.</p>
<dl> 
<dt><b>-X</b></dt> 
<dd>Explicit dictionary.</dd> 
<dt><b>-M</b></dt> 
<dd>Implicit dictionary.</dd> 
<dt><b>-G</b></dt> 
<dd>General rules.</dd> 
<dt><b>-L</b></dt> 
<dd>Lexical classification rules.</dd> 
<dt><b>-P</b></dt> 
<dd>Prefix detection rules.</dd> 
<dt><b>-C</b></dt> 
<dd>Correction rules.</dd>
</dl>
<p>The next group contains options devoted to search mode specification. <br/> These options affect search and test operation. By default (no options) full search will be performed, otherwise only those stages specified explicitly will be included in the search process.</p>
<dl> 
<dt><b>-x</b></dt> 
<dd>Search in the explicit dictionary.</dd> 
<dt><b>-m</b></dt> 
<dd>Try to treat the word as an implicit form.</dd> 
<dt><b>-g</b></dt> 
<dd>Try to apply general rules.</dd>
</dl>
<p>The next group contains only one option that affects insertion new data into the lexical database.</p>
<dl> 
<dt><b>-r</b></dt> 
<dd>Replace mode. For a dictionary this mode causes that the new records replace existing ones with the same key. By default such records are ignored. For rules this mode means that the ruleset content should be fully replaced by the new data. Otherwise new rules are appended to the ruleset.</dd>
</dl>
<p>The last group contains several options affecting program behaviour in general.</p>
<dl> 
<dt><b>-f &lt;file&gt;</b></dt> 
<dd>Use specified file instead of standard input or output.</dd> 
<dt><b>-q</b></dt> 
<dd>Be more quiet than usual: don't print search results as well as warnings about duplicate records.</dd> 
<dt><b>-v</b></dt> 
<dd>Be more verbose than usual: print messages about work stages and final statistical information when finishing.</dd>
</dl> <h2>DATA REPRESENTATION</h2>
<p>Externally all the data are represented textually. For the Russian letters the <b>koi8-r</b> character set is used and only lower case is allowed.</p>
<p>The database itself consists of two dictionaries and four sets of rules. The <b>Explicit</b> dictionary contains the words that are described individually and do not imply any information for other forms. This dictionary is looked up first if the search includes this stage. The <b>Implicit</b> dictionary contains words in some basic form. This dictionary is used to construct pronunciation string for various forms of these words. The basic form of a word is guessed according to the rules from the <b>Classifiers</b> and <b>Prefix detectors</b> rulesets. This is the second stage of search process. If these stages do not bring a result or are not performed the rules from the <b>General</b> ruleset are used to guess stressing word. If no one of these rules can be applied than no guessing is made and search process fails. By default, all three stages are performed, but it can be specified explicitly which ones should be taken in account.</p>
<p>Externally dictionary data are represented by text lines consisting of two fields separated by space. The first field is a Russian word. It serves as a key when searching. Only lowercase Russian letters are allowed here. The second field provides pronunciation string for this word. The pronunciation string is the word itself, but written in such a manner as it should be pronounced. There are three additional symbols allowed in the pronunciation string along with the lowercase Russian letters. The &quot;+&quot; sign can be used to point the stressed letter. It should be placed just after that letter. The &quot;=&quot; sign is used in some cases just in the same manner to point so-called weak stress. The &quot;-&quot; sign can serve as a separator in some complex words. All other symbols are treated as illegal.</p>
<p>There are four rulesets in the database: <b>General</b> rules, <b>Classifiers</b>, <b>Prefix detectors</b> and <b>Correctors</b>. Externally all these rules are represented by strings consisting of one or two fields separated by space. The first field always contains a regular expression which is matched against the word to make a decision whether this rule can be applied.</p>
<p>The only task of <b>General</b> rules is to guess stress in the words when dictionary lookup fails. The rules are tried sequentially until match or the list exhaustion. If match succeeds then the &quot;+&quot; sign is inserted into the word right after the first subexpression match to point stressing position. <br/> These rules do not contain a second field.</p>
<p>For the <b>Classifiers</b> ruleset each rule is checked one by one until match occurs. Then the part from the beginning of the word through to the end of the first subexpression match is extracted and if a second field is present it is appended to the extracted part as a suffix. The resulting string is treated as a basic form of the word, so it is looked up in the <b>Implicit</b> dictionary. If nothing is found the process continues until the ruleset will be exceeded.</p>
<p>When nothing is found in the database for a word in its original form, <b>Prefix detection</b> rules are applied to it sequentially until match occurs. The matched prefix is stripped and replaced by the replacement string if any. Then the result word is searched in the <b>Implicit</b> dictionary. In the case of success the original prefix is restored in the pronunciation string.</p>
<p>The rules from <b>Correctors</b> ruleset are applied to the pronunciation strings instead of the original words. The second field in these rules specifies a regular replacement string where digits serve as subexpression numbers.</p> <h2>SEE ALSO</h2>
<p><b>ru_tts</b>(1),<b>/usr/share/doc/rulex/README.</b></p> <h2>AUTHOR</h2>
<p>Igor B. Poretsky &lt;poretsky@mlbox.ru&gt;.</p>
