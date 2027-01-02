---
title: "simriscparams(7)"
name: "simriscparams"
section: "7"
letter: "s"
url: "/docs/linux/man/7-simriscparams/"
description: "simriscparams – The description of the configuration files"
---

<p>simriscparams – The description of the configuration files</p> <h2>DESCRIPTION</h2>
<p>This page describes the organization of the <b>simrisc</b> configuration files. These files are formatted like standard unix configuration files. Lines are interpreted after removing initial white-space (blanks and tabs) and after removing all characters from lines starting at the first <i>#</i> character: this is considered comment and is ignored. If a line (not containing a <i>#</i> character) ends in a backslash (<i>\</i>), then the next line (initial white-space removed) is appended to the current line.</p>
<p>Note that all parameter identifiers are interpreted case sensitively. E.g., <i>Costs:</i> is a different parameter than <i>costs:</i>. The numeric values used in this man-page are for illustration purposes only. Some restrictions apply though: standard deviations cannot be negative; proportions and probabilities must lie in the range 0..1; multiple probabilities (like the ones used for breast densities) must add up to 1; etc. If restrictions apply then they are mentioned at the various parameter descriptions below.</p> <h2>DEFAULT CONFIGURATION FILE</h2>
<p>The configuration file provided in the <b>simrisc</b> distribution is <br/> <i>/usr/share/doc/simrisc/simrisc.gz</i>.</p>
<p>Usually this file is unzipped by the user to the user’s <i>~/.config</i> directory:</p>
<pre>    gunzip &lt; /usr/share/doc/simrisc/simrisc.gz &gt; ~/.config/
   </pre><p>whereafter <i>~/.config/simrisc</i> can be edited to contain local modifications.</p><p>Various parameters specify probability distributions. Usually the <i>Normal</i> distribution is specified. The program also recognizes the <i>LogNormal</i> and <i>Uniform</i> distributions, and uses the <i>Beta</i> distribution when handling parameter variations of the beta parameter used for lung cancer simulations (note that the similarity of the names <i>beta</i> (the parameter) and <i>Beta</i> (the distribution) is sheer accidentally).</p>
<p>Parameter specifications start with keywords, followed by a colon. All keywords are covered below. The format of the specifications is fixed, but empty lines and white space may be used to improve the specifications’ readabilities.</p>
<p>Parameter specifications starting with uppercase letters (like <i>Scenario:</i>) specify (sub)sections and contain no additional specifications. Specifications starting with lowercase letters (like <i>ageGroup:</i>) are followed by actual parameter values.</p>
<p>The configuration file must define all parameters of all configuration sections, but configuration parameters can be modified using a separate analysis file or they can be modified by command-line parameters.</p>
<p>Several section namess are optional, e.g., `<i>Scenario:</i>’. In this manual page the label `<i>(opt.)</i>’ is appended to the names of those sections. In actual confiuration specifications they can stil be used, but they can also completely be omitted.</p> <h2>Section `Scenario:’ (opt.)</h2>
<p>This section may start with a line containing <i>Scenario:</i> and specifies some general parameters of the simulation process. The default configuration file contains the following specifications:</p>
<dl> 
<dt>o</dt> 
<dd><i>spread: false</i> <br/> when specified as <i>true</i> parameter spreading is used;</dd> 
<dt>o</dt> 
<dd><i>iterations: 1</i> <br/> the (positive) number of iterations used in a simulation loop;</dd> 
<dt>o</dt> 
<dd><i>generator: fixed</i> <br/> in addition to <i>fixed</i> the modes <i>random</i> and <i>increasing</i> are available. <br/> This parameter specificies the way <i>simrisc’s</i> random number generators are initialized. When mode <i>fixed</i> is used the random number generators are initialized with <i>seed’s</i> value; mode <i>random</i> results in the random number generators being initialized by randomly selected seeds and <i>seed</i> (below) is not used; mode <i>increasing</i> results in incrementing the seeds of the random number generators by a fixed increment at each iteration;</dd> 
<dt>o</dt> 
<dd><i>seed: 1</i> <br/> the (positive) value to seed the random number generator with. This parameter is ignored when <i>generator: random</i> was specified;</dd> 
<dt>o</dt> 
<dd><i>cases: 1000</i> <br/> the (positive) number of cases being simulated;</dd> 
<dt>o</dt> 
<dd><i>death: ...</i> <br/> the <i>death:</i> parameter may either be followed by the path to a file (if its initial character is a tilde (~) it is replaced by the user’s home directory; if it’s a plus (+) it is replaced by the base directory (specified with the <i>--base</i> option, see the <b>simrisc</b>(1) man-page)), or it must be followed by 101 cumulative death proportions, where each line starts with <i>&lt;nr&gt;:</i>, where <i>&lt;nr&gt;</i> is the next order number to read. The default configuration file specifies: <pre>   death:
      1: .00000 .00000 .00000 .00000 .00000 .00000 .00000 .00000 .00000 .00000
     11: .00000 .00000 .00000 .00000 .00000 .00000 .00000 .00000 .00000 .00000
     21: .00000 .00014 .00028 .00042 .00056 .00070 .00106 .00142 .00178 .00214
     31: .00250 .00382 .00514 .00646 .00778 .00910 .01118 .01326 .01534 .01742
     41: .01950 .02312 .02674 .03036 .03398 .03760 .04414 .05068 .05722 .06376
     51: .07030 .07776 .08522 .09268 .10014 .10760 .11564 .12368 .13172 .13976
     61: .14780 .15718 .16656 .17594 .18532 .19470 .20658 .21846 .23034 .24222
     71: .25410 .27560 .29710 .31860 .34010 .36160 .39368 .42576 .45784 .48992
     81: .52200 .56240 .60280 .64320 .68360 .72400 .75826 .79252 .82678 .86104
     91: .89530 .90962 .92394 .93826 .95258 .96690 .97104 .97518 .97932 .98346
    101: .98760
       </pre> which are the 101 cumulative death proportions used for breast cancer simulations.</dd> 
 
<dd>If the 101 cumulative death proportions are available in, e.g., the user’s <i>.config/</i> directory as the file <i>cumdeath</i> then the specification could have been: <pre>    death:  ~/.config/cumdeath
       </pre> which might be convenient when using different values in <i>Analysis:</i> specifications (see section <i>ANALYSES</i> in the <b>simrisc</b>(1) man-page).  </dd>
</dl> <h2>Section `Costs:’ (opt.)</h2>
<p>This section may start with a line containing <i>Costs:</i> and specifies several parameters used for cost-calculations. Modality-specific cost parameters are specified in Section <i>Modalities:</i> (see below). The default configuration file specifies:</p>
<dl> 
<dt>o</dt> 
<dd><i>biop: 176</i> <br/> the (positive) cost of performing a biopsy;</dd> 
<dt>o</dt> 
<dd><i>diameters: 0: 6438 20: 7128 50: 7701</i> <br/> pairs of <i>diameter: cost</i> values specifying the treatment cost starting at the specified tumor diameter, up to the next pair’s diameter (if specified) or all diameters starting at the diameter specified at the last pair. The first diameter <i>must</i> be 0. The second value of each pair specifies the (non-negative) treatment costs for that age-group.</dd> 
<dt>o</dt> 
<dd><i>Discount: (opt.)</i> <br/> the costs discount proportion starting at some age. This line is optional but the followed two additional lines are required: the line <i>discount:</i> contains two values specifying, respectively, the discount proportions for breast- and lung-cancer simulations. When only one proportion is specified it represents the proportion of the actually used simulation type (i.e., breast- or lung-cancer); the line <i>age:</i> specifies the discount’s starting age (for both simulation types). The specified age does not have to be an integral value. A decimal fraction (like 50.5) can also be used. When the used parameters are requested (i.e., when using the <i>--parameters</i> option) the age is rounded to two decimals: <pre>    Discount:       # breast    lung
        proportion:      0      .04
        age: 50
        </pre>  </dd>
</dl> <h2>Section `BreastDensities:’</h2>
<p>This section starts with a line containing <i>BreastDensities:</i> which are used with breast-cancer simulations. It defines breast density values for various age groups, covering ages 0 through the maximum age for simulated cases. The default configuration file contains the following specifications:</p>
<pre>    #                  bi-rad:  a       b       c       d
    ageGroup:  0  - 40         0.05    0.30    0.48    0.17
               40 - 50         0.06    0.34    0.47    0.13
               50 - 60         0.08    0.50    0.37    0.05
               60 - 70         0.15    0.53    0.29    0.03
               70 - *          0.18    0.54    0.26    0.02
       </pre>
<p>Optionally, each line may start with an <i>ageGroup:</i> specification, which is required for the first specification line. <br/> Age groups are half-open ranges: starting at their first ages, and ending at (but not including) their second ages. <br/> The first ages of subsequent age groups can be omitted (in which case the group starts at the second age of the previous group) or they must be equal to the second ages of their previous age groups. <br/> For the last age group the specification <i>*</i> can be used, indicating that all ages at or above the last age group’s begin age are handled by that group. E.g., the above specifications could also have been</p>
<pre>    ageGroup:  0  - 40         0.05    0.30    0.48    0.17
                  - 50         0.06    0.34    0.47    0.13
                  - 60         0.08    0.50    0.37    0.05
                  - 70         0.15    0.53    0.29    0.03
                  - *          0.18    0.54    0.26    0.02
 </pre>
<p>Specified ages do not have to be integral values. Decimal fractions (like 40.5) can also be specified. When the used parameters are requested (i.e., when using the <i>--parameters</i> option) ages are rounded to two decimals. For each age group the probabilities of the four bi-rad classifications must sum to 1.0.</p> <h2>Section Modalities: (opt.)</h2>
<p>This section may start with a line containing <i>Modalities:</i> and specifies cancer-scanning modalities. Currently three modalities are supported for breast-cancer simulations: <i>Mammo, Tomo, MRI</i>, and one modality is supported for lung-cancer simulations: <i>CT</i>.</p>
<p>Some modalities specify age groups, which are (like the age ranges used for <i>breastDensities</i>) half-open ranges: they start at their first ages, and end at (not including) their second-ages, while subsequent age ranges must connect. Also, the last age group may use the end-age specification <i>*</i>.</p>
<p>The default configuration file contains (below the line <i>Modalities:</i>) the following specifications (if modalities aren’t used their specifications are optional):</p>
<dl> 
<dt>o</dt> 
<dd><i>CT:</i> <br/> The <i>CT</i> modality is used when performing lung cancer simulations. The screening costs are used instead of the value configured at the <i>Costs: biop:</i> specification. The <i>diagnosis:</i> costs specifies the costs of performing a CT-scan. The <i>M0</i> and <i>M1</i> values specify the costs when, respectively, no metastatis or a matastasis has been detected.</dd> 
 
<dd>The radiation dose of <i>CT</i> scans is configured at the <i>CT: dose:</i> specification. The sensitivity depends on the tumor diameter. For tumor sizes between 3 and 5 mm. the sensitivity is computed using the formula <i>(.5 * diameter - 1..5) * 100</i> (e.g., 50% for tumors of 4 mm.)</dd> 
 
<dd>The default configuration file contains the following <i>CT</i> specifications: <pre>    CT:
        #        screening    diagnosis    M0      M1   (M0, M1: Table S3)
        costs:      176         1908      37909   56556
        dose:  1
        #               diam.   value (must be integral 0..100 or -1)
        sensitivity:    0 - 3:  0
                        3 - 5:  -1  # formula: (.5 * diam - 1.5) * 100
                        5 - *:  100
        #               mean    stddev  dist
        specificity:    .992    .076    Normal
            </pre> Optionally, each <i>sensitivity</i> specification line may start with a <i>sensitivity:</i> specification, which is required for the first specification line.  </dd> 
<dt>o</dt> 
<dd><i>Mammo:</i> <br/> For the <i>Mammo</i> modality the costs, radiation doses and <i>m:</i> parameter specifications per bi-rad category, specificity probabilities for age groups, the parameters of the beta-function, and the systematic error probability must be specified. <br/> The <i>Mammo</i> sensitivity is computed using the beta-function published by Isheden and Humphreys (2017, Statistical Methods in Medical Research, 28(3), 681-702). From a randomly generated probability and the case’s age the case’s bi-rad category is determined and that category is then used to select the m-parameter that is used in the beta-function. <br/> The default configuration file contains the following <i>Mammo</i> specifications: <pre>    Mammo:
        costs:          64
        #      bi-rad:  a       b       c       d
        dose:           3       3       3       3
        m:             .136    .136    .136    .136
        #             ageGroups:
        specificity:  0 - 40:  .961     40 - *: .965
        #       1       2       3        4
        beta:  -4.38    .49     -1.34    -7.18
        systematicError:  0.1
       </pre> Specified ages do not have to be integral values and the begin-age of the second age group can optionally be omitted. Decimal fractions (like 40.5) can also be specified. When the used parameters are requested (i.e., when using the <i>--parameters</i> option) ages are rounded to two decimals.</dd> 
<dt>o</dt> 
<dd><i>Tomo:</i> <br/> For the <i>Tomo</i> modality the costs, radiation doses per bi-rad category, sensitivity probabilities per bi-rad category, and specificity probabilities for age groups must be specified. <br/> The default configuration file contains the following <i>Tomo</i> specifications: <pre>    Tomo:
        costs:         64
        #      bi-rad:  a       b       c       d
        dose:           3       3       3       3
        sensitivity:    .87     .84     .73     .65
        #             ageGroups:
        specificity:  0 - 40:  .961     40 - *: .965
      </pre> Specified ages do not have to be integral values and the begin-age of the second age group can optionally be omitted. Decimal fractions (like 40.5) can also be specified. When the used parameters are requested (i.e., when using the <i>--parameters</i> option) ages are rounded to two decimals.</dd> 
<dt>o</dt> 
<dd><i>MRI:</i> <br/> For the <i>MRI</i> modality the costs, and the sensitivity and specificity probabilities must be specified. <br/> The default configuration file contains (below the line <i>MRI:</i>) the following specifications: <pre>        costs:         280
        #                 proportion:
        sensitivity:      .94
        specificity:      .95
        </pre>  </dd>
</dl> <h2>Section `Screening:’ (opt.)</h2>
<p>This section may start with a line containing <i>Screening:</i> and it specifies the ages at which screenings are performed, the used screening modality/modalities for each of the used screening ages, and the probabilities that screening rounds are attended. If no screening rounds should be used then specify a single round-specification line:</p>
<pre>    round: none
        </pre>
<p>Otherwise, the first screening round must start with the keyword <i>round:</i> followed by an age, which in turn is followed by a list of at least one space delimited modality specification. Subsequent screening round specifications may optionally start with the keyword <i>round:</i>. Currently <i>Mammo, Tomo, MRI</i> and <i>CT</i> are available. <i>Mammo, Tomo,</i> and <i>MRI</i> can be specified when performing breast-cancer simulations, <i>CT</i> can be specified when performing lung-cancer simulations. The default configuration file contains the following <i>round</i> specifications:</p>
<pre>    # round:     50  CT
    #            52  CT
    #            54  CT
    #            56  CT
    #            58  CT
    #            60  CT
    #            62  CT
    #            64  CT
    #            66  CT
    #            68  CT
    #            70  CT
    #            72  CT
    #            74  CT
    round:     50  Mammo
               52  Mammo
               54  Mammo
               56  Mammo
               58  Mammo
               60  Mammo
               62  Mammo
               64  Mammo
               66  Mammo
               68  Mammo
               70  Mammo
               72  Mammo
               74  Mammo
        </pre>

<p>The probability that a case will attend a screening round is specified by the <i>attendanceRate:</i> parameter:</p>
<pre>    #                   probability:
    attendanceRate:     .8
    </pre>
 <h2>Section `Tumor:’ (opt.)</h2>
<p>This section may start with a line containing <i>Tumor:</i> and it specifies the characteristics of tumors. Several of the parameters in this section can be varied by specifying <i>spread: true</i> in the section <i>Scenario:</i>, in which case statistical variations are applied to these parameters.</p>
<p>Supported distributions are <i>Normal, Uniform, LogNormal,</i> and (for the lung-cancer’s <i>Beir7</i> parameters) the <i>Beta</i> distribution. If <i>value</i> is the specified <i>value</i> parameter value, and <i>spread</i> the specified <i>spread</i> parameter then the values that are actually used during the simulations are:</p>
<dl> 
<dt>o</dt> 
<dd>when using the <i>Normal</i> distribution <i>N(mean, stddev)</i>: <pre>   N(value, spread)</pre> </dd> 
<dt>o</dt> 
<dd>when using the <i>Uniform</i> distribution <i>U(begin, end)</i>: <pre>   U(value - spread / 2, value + spread / 2)</pre> </dd> 
<dt>o</dt> 
<dd>when using the <i>LogNormal</i> distribution <i>L(mean, stddev)</i>: <pre>   L(value, spread)</pre> </dd> 
<dt>o</dt> 
<dd>the <i>Beta</i> distribution is used when requestin lung cancer simulations. For male cases the 95% confidence intervals for the <i>beta</i> parameters ranges from .15 to .70, for female cases it ranges from .94 to 2.10, and values drawn from these distributions are used when <i>spread: true</i> has been specified (see also section <b>BETA</b> <b>DISTRIBUTIONS</b>).  </dd>
</dl>
<p>The <i>spread</i> parameters may not be negative. If <i>spread</i> values are configured then their distributions must also be specified. If <i>spread</i> is not specified, then the <i>value</i> parameter won’t vary if <i>spread: true</i> is specified in the <i>Scenario</i> section. The same holds true for the <i>Beta</i> distribution: if no spreading should be applied, even though <i>spread: true</i> was specified, then the <i>Beta</i> distribution’s specificatins should be omitted.</p>
<p>The <i>Tumor:</i> section has four subsections: <i>Beir7:, Growth, Incidence:,</i> <i>Survival:,</i> and <i>S3:</i>. They contain the following parameter specifications:</p>
<p><b>Beir7:</b></p>
<p>BEIR (tumor induction) parameters: only tumor induction type 7 (i.e., beir7) is used. The default configuration file contains specifications for breast cancer simulations and for male and female lung cancer simulations:</p>
<pre>        #    eta   beta  spread   dist.
    breast:  -2.0   0.51   0.32  Normal
    #                            Beta-distribution parameters:
    # LC:    eta   beta  dist    constant factor   aParam    bParam
    male:    -1.4   .32  Beta    .234091  1.72727  2.664237  5.184883
    female:  -1.4  1.40  Beta    .744828   .818966 3.366115  4.813548
       </pre><p>If <i>spread: true</i> is specified then the actually used <i>beta</i> parameters are drawn from their respective distributions.</p><p>See also National Research Council. 2006. Health Risks from Exposure to Low Levels of Ionizing Radiation: BEIR VII Phase 2. Washington, DC: The National Academies Press (https://doi.org/10.17226/11340).</p>
<p><b>Growth:</b></p>
<p>Tumor growth specifications consist of three elements: start diameters, self-detect parameterss and doubling time specifications.</p>
<p>The <i>start</i> parameters define the start diameters (in millimeters) of emerging tumors used with respectively, breast and lung cancer simulations. The default configuration file specifies</p>
<pre> 
        # breast lung 
    start:   5     3
    </pre>

<p>The default configuration file contains the following specifications of the self-detect parameters for breast and lung cancer simulations:</p>
<pre>    #selfDetect:      # stdev      mean     spread    dist
  breast:             2.01375     18.5413   2.31637   Normal
  lung:               1.0141      20.8426   1.84043   Normal
        </pre>

<p>Four parameters are used when determining the diameter at which self-detection is possible. These parameters are:</p>
<dl> 
<dt>o</dt> 
<dd>the standard deviation (<i>stdev</i>) used by the lognormal distribution to compute the diameter at which self-detection occurs. This parameter is required and cannot be negative;</dd> 
<dt>o</dt> 
<dd>the <i>mean</i> (see below) used by the lognormal distribution. This parameter is required and cannot be negative. Its value will vary using the following two parameters if <i>spread: true</i> was specified;</dd> 
<dt>o</dt> 
<dd>the spread (standard deviation) used by the distribution that is used to vary the mean if <i>spread: true</i> was specified. It can be omitted in which case the mean won’t vary;</dd> 
<dt>o</dt> 
<dd>the distribution used to vary the mean. If the previous parameter is omitted then this parameter must also be omitted.  </dd>
</dl>
<p>The actually used self-detect diameter is computed using:</p>
<pre>    diameter = L(mean, stdev)
   </pre>

<p>Finally, the <i>Growth:</i> subsection also defines tumor doubling times for various age groups when using breast cancer simulations and for all ages when using lung cancer simulations.</p>
<p>Doubling times are computed like the self-detect diameters, i.e., using millimeters and lognormal distributions. Thus, for each age group and for the lung cancer simulation four parameters are specified (of which the final two are optional): the standard deviation of the lognormal distribution, the mean value of the lognormal distribution, and the spread and name of the distribution that is used when <i>spread: true</i> was specified.</p>
<p>The age groups (used with breast cancer simulations) must cover ages 0 through the maximum age for simulated cases, and are specified as described at section <i>BreastDensities:</i>. The default configuration file contains the following specifications:</p>
<pre>    DoublingTime:
        #                    stdev      mean     spread   dist.
        ageGroup:  1 - 50:   1.84043    79.838   1.53726  Normal
                  50 - 70:   1.29693    157.591  1.1853   Normal
                  70 - * :   1.56831    188.67   1.2586   Normal
        #     all ages        stdev     mean     spread   dist.
        lung:                 1.23368   98.4944  2.09594  Normal
   </pre><p>Optionally, each <i>ageGroup</i> line may start with an <i>ageGroup:</i> specification, which is required for the first specification line.</p>
<p><b>Incidence: (opt.)</b></p>
<p>For breast cancer simulations three carrier types are supported: <i>Normal, BRCA1</i> and <i>BRCA2</i>. Each having a probability of occurrence. The probabilities of these carriers must add to 1. In the default configuration file <i>BRCA1</i> and <i>BRCA2</i> are specified, but their probabilties are set to 0, in which case their specifications can also be removed from configuration files.</p>
<p>Each carrier is identified by name (i.e., when performing breast cancer simulations <i>Breast:, BRCA1:</i>, and <i>BRCA2</i>; when performing lung cancer simulations: <i>Male:</i> and <i>Female:</i>) followed by their parameter specifications:</p>
<dl> 
<dt>o</dt> 
<dd>for breast cancer simulations: the probability that the carrier is observed;</dd> 
<dt>o</dt> 
<dd>the lifetime risk: three parameters specifying a probability;</dd> 
<dt>o</dt> 
<dd>the mean age: three parameters specifying the mean age,;</dd> 
<dt>o</dt> 
<dd>the standard deviation used when computing the risk of getting a tumor. As this standard deviation is used in the denominator of expressions it must be larger than zero.  </dd>
</dl>
<p>The lifetime risk, mean age and standard deviation parameters may optionally be followed by the standard deviation (spread) and distribution used to vary the probability when <i>spread: true</i> is specified;</p>
<p>The default configuration file contains these specifications:</p>
<pre>    Male:
        #                   value   spread  distr.
        lifetimeRisk:         .22   .005    Normal
        meanAge:            72.48  1.08     Normal
        stdDev:              9.28  1.62     Normal
    Female:
        #                   value   spread  distr.
        lifetimeRisk:         .20   .004    Normal
        meanAge:            69.62  1.49     Normal
        stdDev:              9.73  1.83     Normal
    Breast:
        probability:    1
        #                   value   spread  distr.
        lifetimeRisk:         .226  .0053   Normal
        meanAge:            72.9    .552    Normal
        stdDev:             21.1
    BRCA1:
        probability:    0
        #                   value   spread  distr.
        lifetimeRisk:         .96
        meanAge:            53.9
        stdDev:             16.51
     BRCA2:
        probability:    0
        #                   value   spread  distr.
        lifetimeRisk:         .96
        meanAge:            53.9
        stdDev:             16.51
   </pre><p>Instead of specifying the parameters of a distribution, a <i>riskTable</i> can also be used. If a <i>riskTable</i> is specified at a category (i.e., <i>Male: .. BRCA2:</i>) then the <i>lifetimeRisk, meanAge,</i> and <i>stdDev</i> parameters are ignored. A <i>riskTable</i> specification contains pairs of values. The first value of a pair specifies an age, the second value the probability of a tumor developing until that age. Both ages and probabilities must be cumulative and at least two pairs must be specified.</p><p>Unless specified in the <i>riskTable</i> specification itself <b>simrisc</b> adds a pair <i>0, .00</i> at the beginning, and an age specification <i>100</i> at the end. Its cumulative tumor probability is computed using linear extrapolation of the two age values before age 100, using a maximum value of 1.00. For ages in between pairs of age values linear interpolation is used, using the surrounding age specifications. Here is a (fictitious) example of a <i>riskTable</i> specification in the <i>Male:</i> category:</p>
<pre>    Male:
        riskTable: 
            40 .01      50 .1       55 .15      60 .22      
            65 .55      70 .62      75 .67
        </pre>

<p><b>Survival: (opt.)</b></p>
<p>For breast cancer simulations four types of survival parameters must be specified. Each type (a..d) specifies a mean, and (optionally) a spread and distribution (which are used when <i>spread: true</i> has been specified). The default configuration file specifies:</p>
<pre>    #              value        spread      dist:
    type:  a        .00004475   .000004392  Normal
           b       1.85867      .0420       Normal
           c       -.271        .0101       Normal
           d       2.0167       .0366       Normal
           e       1.00         .01         Normal
        </pre><p>Optionally, each line may start with a <i>type:</i> specification, which is required for the first specification line.</p>
<p>The <i>e</i> parameters can be used to estimate relative survival if not enough data are available (and can reflect the quality of care). The value 1 indicates that enough data are available to estimate survival using the <i>a</i> to <i>d</i> parameters. If not enough data are available the <i>e</i> parameter can be used to adjust the survival estimate to correct the use of the <i>a</i> to <i>f</i> parameters to the quality level of the medical care relative to a country for which the <i>a</i> to <i>d</i> parameters are available. E.g., in Dutch breast cancer research studying the survival in Indonesia the value 0.9 was used since using that factor in combination with the provided <i>a</i> to <i>d</i> parameter values the correct survival probabilities for Indonesia were obtained.</p>
<p>When performing breast cancer simulations TNM indices (cf. the description of the S3 table below) are also determined. With breast cancer simulations the second TNM value is always 0, and the first TNM value is, as with table S3, determined by the tumor’s diameter. The default configuration file contains the following <i>bc:</i> specification (see also option <i>--tnm</i>):</p>
<pre>    #  BC TNM categories thru (&lt;=) diameters (mm):
    bc:        20  50   *
    #  TNM:    T1  T2  T3
        </pre><p>(cf. https://www.cancerresearchuk.org/about-cancer/breast-cancer/stages-types-grades/tnm-staging).</p><p>For lung cancer simulations table <i>S4</i> is used to determine the a..e parameters. Table <i>S4</i> contains four categories (lung0..lung3) defining these a..e parameters, where (for a known cancer’s diameter) the category is randomly determined using table <i>S3</i> (see below).</p>
<p>Table <i>S4</i> is appended to the breast cancer specifications. The default configuration file contains the following specifications of table <i>S4</i>:</p>
<pre>   # table S4: 4 columns per a..d parameter
   # lungX: X is table S4’s column index
   lung0: a        .00143      .00095      Normal
          b       1.84559      .33748      Normal
          c       -.22794      .07823      Normal
          d       1.06799      .16226      Normal
          e       1.00         .01         Normal
   lung1: a        .01530      .00381      Normal
          b       1.69434      .10979      Normal
          c       -.19358      .02105      Normal
          d        .66690      .03869      Normal
          e       1.00         .01         Normal
   lung2: a        .78600      .29815      Normal
          b        .69791      .05425      Normal
          c        .0          .0          Normal
          d        .0          .0          Normal
          e       1.00         .01         Normal
   lung3: a       1.25148      .32305      Normal
          b        .77852      .34149      Normal
          c        .0          .0          Normal
          d        .0          .0          Normal
          e       1.00         .01         Normal
        </pre><p>Optionally, each subsequent line following the first <i>lung0: .. lung3:</i> line may repeat its <i>lung1: .. lung3:</i> label.</p><p><b>S3: (opt.)</b></p>
<p>With lung cancer specifications tables <i>S3</i> and <i>S4</i> are used to determine the survival parameters. The tumor’s diameter determines the row of table S3, and then its column is randomly determined using the probabilities listed in S3’s rows. For each row the probabilities must sum to 1. Once the S3 column has been determined the column index which of the <i>lungX:</i> specifications is used. The row and column indices are 0-based. E.g., if a tumor diameter is 24, then row 2 (diameter &lt;= 30) is selected. Then, if the random value is .630, column 1 is used (column N1-3,M0). Whenever a tumor is present these pairs of indices are reported in the comma-separated data file in the column marked as <i>TNM</i>, using an entry like <i>2,1</i>.</p>
<p>The default configuration file contains the following table <i>S3</i>:</p>
<pre>    S3:
       #      diameter (mm)
       # T-row    &lt;=       N0,M0   N1-3,M0   N1-3,M1a-b   N0-3M1c
       prob:      10:       .756    .157      .048        .039       # T1a,b
                  20:       .703    .197      .055        .045       # T1b
                  30:       .559    .267      .095        .078       # T1c
                  50:       .345    .351      .167        .137       # T2a,b
                  70:       .196    .408      .218        .178       # T3
                   *:       .187    .347      .256        .210       # T4
        </pre><p>Optionally, each line may start with a <i>prob:</i> specification, which is required for the first specification line.
<br/>
(cf. https://www.sciencedirect.com/science/article/pii/S2667005421000491 and Table 1 of its appendix: https://ars.els-cdn.com/content/image/1-s2.0-S2667005421000491-mmc1.pdf)</p><h2>BETA DISTRIBUTIONS</h2>
<p>Values generated from Beta distributions range between 0 and 1 (cf. https://en.wikipedia.org/wiki/Beta_distribution). The Beta distribution is computed using two Gamma distributions (cf. https://www.fmrib.ox.ac.uk/datasets/techrep/tr03tb1/tr03tb1/node24.html, https://stats.stackexchange.com/questions/502146/how-does-numpy-generate-samples-from-a-beta-distribution):</p>
<pre>    gamma1 = Gamma(aParam, 1)
    Beta(aParam, bParam) = gamma1 / (gamma1 + Gamma(bParam, 1))
        </pre>
<p>When using lung cancer simulations the 95% confidence interval (CI) for male cases ranges from .15 to .70, with a mean value of .32, and for women ranging from .94 to 2.10 with a mean value of 1.40.</p>
<p>The male and female CI ranges are transformed to .025 to .975 ranges using linear transformations. To transform values <i>x</i> from the male range to the .025 to .975 range the transformation <i>y = 1.72727 * x - .234091</i> is used, and to transform back the transformation <i>(y + .234091) / 1.72727</i> is used. For the female CI the transformations are <i>y = .818966 * x - .744828</i> and <i>(y + .744828) / .818966</i>.</p>
<p>The <i>aParam</i> and <i>bParam</i> values are determined by first generating 1000 values so that their CI span the range 0.025 to .975, with a mean value of 0.318635 (for male cases) and 0.401724 (for female cases). Next the parameters of the corresponding beta distribution were estimated using maximum likelihood fitting, resulting in <i>aParam = 2.664237</i> and <i>bParam = 5.184883</i> for the distribution used with male lungcancer simulations, and <i>aParam = 3.366115</i> and <i>bParam = 4.813548</i> for the distribution used with female lungcancer simulations.</p>
<p>The default configuration file shows these values at the Beir7 beta parameters.</p> <h2>PARAMETER RESPECIFICATION</h2>
<p>Parameters can be respecified by defining a separate parameter configuration file or by providing alternate parameter specifications in <i>Analysis:</i> sections of the program’s input file, or by providing alternative parameter specifications as command-line arguments (cf. the <b>simrisc</b>(1) man-page)</p> <h2>FILES</h2>
<p><b>Configuration files</b></p>
<dl> 
<dt>o</dt> 
<dd><i>~/.config/simrisc</i>: the default location of the program’s configuration file;</dd> 
<dt>o</dt> 
<dd>the <b>simrisc</b> distribution archive contains the default configuration file as <i>simrisc-VERSION/stdconfig/simrisc</i>, where <i>VERSION</i> is replaced by <b>simrisc</b>’s actual release version;</dd> 
<dt>o</dt> 
<dd>when installing <b>simrisc</b> using Linux distribution archives (e.g., <i>.deb</i> files) the default configuration file is commonly available as <i>/usr/shared/doc/simrisc/simrisc.gz</i>  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>simrisc</b>(1)</p> <h2>BUGS</h2>
<p>Versions before version 15.03.00 should not be used for lung cancer simulations.</p> <h2>COPYRIGHT</h2>
<p>This is free software, distributed under the terms of the GNU General Public License (GPL).</p> <h2>AUTHOR</h2>
<p>Frank B. Brokken (<b>f.b.brokken@rug.nl</b>),</p>
