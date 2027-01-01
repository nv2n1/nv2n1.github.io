---
title: "SvmTheoreticalSpectrumGeneratorTrainer(1)"
name: "svmtheoreticalspectrumgeneratortrainer"
section: "1"
letter: "s"
url: "/docs/linux/man/1-svmtheoreticalspectrumgeneratortrainer/"
description: "topp – library for LC/MS data management and analysis – tools"
---

<p>topp – library for LC/MS data management and analysis - tools</p>
 <h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>topp</b> package that brings a set of binary tools to build the OpenMS proteomics pipeline (topp). OpenMS offers an infrastructure for the development of mass spectrometry-related software and powerful 2D and 3D visualization solutions. OpenMS offers analyses for various quantitation protocols, including label-free quantitation, SILAC, iTRAQ, SRM, SWATH… It provides build-in algorithms for de-novo identification and database search, as well as adapters to other state-of-the art tools like X!Tandem, Mascot, OMSSA… OpenMS supports the Proteomics Standard Initiative (PSI) formats for MS data and supports easy integration of tools into workflow engines like Knime, Galaxy, WS-Pgrade, and TOPPAS via the TOPPtools concept and a unified parameter handling.</p>
 <h2>AVAILABLE MODULES</h2>
<p><b>AccurateMassSearch</b> -- Match MS signals to molecules from a database by mass.</p>
<p><b>AssayGeneratorMetabo</b> -- Assay library generation from DDA data (Metabolomics).</p>
<p><b>BaselineFilter</b> -- Removes the baseline from profile spectra using a top-hat filter.</p>
<p><b>CVInspector</b> -- A tool for visualization and validation of PSI mapping and CV files.</p>
<p><b>ClusterMassTraces</b> -- Creates pseudo spectra.</p>
<p><b>ClusterMassTracesByPrecursor</b> -- Correlate precursor masstraces with fragment ion masstraces in SWATH maps based on their elution profile.</p>
<p><b>CometAdapter</b> -- Annotates MS/MS spectra using Comet.</p>
<p><b>CompNovo</b> -- Performs a de novo peptide identification using the CompNovo engine.</p>
<p><b>CompNovoCID</b> -- Performs a de novo peptide identification using the CompNovo engine.</p>
<p><b>ConsensusID</b> -- Computes a consensus of peptide identifications of several identification engines.</p>
<p><b>ConsensusMapNormalizer</b> -- Normalizes maps of one consensusXML file.</p>
<p><b>CruxAdapter</b> -- Identifies MS/MS spectra using Crux.</p>
<p><b>DTAExtractor</b> -- Extracts spectra of an MS run file to several files in DTA format.</p>
<p><b>DatabaseFilter</b> -- Filters a protein database (FASTA format) based on identified proteins.</p>
<p><b>DatabaseSuitability</b> -- Computes a suitability score for a database which was used for a peptide identification search. Also reports the quality of LC-MS spectra.</p>
<p><b>DeMeanderize</b> -- Orders the spectra of MALDI spotting plates correctly.</p>
<p><b>Decharger</b> -- Decharges and merges different feature charge variants of the same peptide.</p>
<p><b>DecoyDatabase</b> -- Create decoy sequence database from forward sequence database.</p>
<p><b>Digestor</b> -- Digests a protein database in-silico.</p>
<p><b>DigestorMotif</b> -- digests a protein database in-silico.</p>
<p><b>EICExtractor</b> -- Extracts intensities from dedicates positions in a LC/MS map.</p>
<p><b>ERPairFinder</b> -- Util which can be used to evaluate pair ratios on enhanced resolution (zoom) scans.</p>
<p><b>Epifany</b> -- Runs a Bayesian protein inference.</p>
<p><b>ExecutePipeline</b> -- Executes workflows created by TOPPAS.</p>
<p><b>ExternalCalibration</b> -- Applies an external mass recalibration.</p>
<p><b>FFEval</b> -- Evaluation tool for feature detection algorithms.</p>
<p><b>FalseDiscoveryRate</b> -- Estimates the false discovery rate on peptide and protein level using decoy searches.</p>
<p><b>FeatureFinderCentroided</b> -- Detects two-dimensional features in LC-MS data.</p>
<p><b>FeatureFinderIdentification</b> -- Detects features in MS1 data based on peptide identifications.</p>
<p><b>FeatureFinderIsotopeWavelet</b> -- Detects two-dimensional features in LC-MS data.</p>
<p><b>FeatureFinderMRM</b> -- Detects two-dimensional features in LC-MS data.</p>
<p><b>FeatureFinderMetabo</b> -- Assembles metabolite features from centroided (LC-)MS data using the mass trace approach.</p>
<p><b>FeatureFinderMetaboIdent</b> -- Detects features in MS1 data based on metabolite identifications.</p>
<p><b>FeatureFinderMultiplex</b> -- Determination of peak ratios in LC-MS data.</p>
<p><b>FeatureFinderSuperHirn</b> -- Finds mass spectrometric features in mass spectra.</p>
<p><b>FeatureLinkerLabeled</b> -- Groups corresponding isotope-labeled features in a feature map.</p>
<p><b>FeatureLinkerUnlabeled</b> -- Groups corresponding features from multiple maps.</p>
<p><b>FeatureLinkerUnlabeledKD</b> -- Groups corresponding features from multiple maps.</p>
<p><b>FeatureLinkerUnlabeledQT</b> -- Groups corresponding features from multiple maps.</p>
<p><b>FidoAdapter</b> -- Runs the protein inference engine Fido.</p>
<p><b>FileConverter</b> -- Converts between different MS file formats.</p>
<p><b>FileFilter</b> -- Extracts or manipulates portions of data from peak, feature or consensus-feature files.</p>
<p><b>FileInfo</b> -- Shows basic information about the file, such as data ranges and file type.</p>
<p><b>FileMerger</b> -- Merges several MS files into one file.</p>
<p><b>FuzzyDiff</b> -- Compares two files, tolerating numeric differences.</p>
<p><b>GNPSExport</b> -- Tool to export consensus features into MGF format.</p>
<p><b>GenericWrapper</b> -- Allows the generic wrapping of external tools.</p>
<p><b>HighResPrecursorMassCorrector</b> -- Corrects the precursor mass and charge determined by the instrument software.</p>
<p><b>IDConflictResolver</b> -- Resolves ambiguous annotations of features with peptide identifications.</p>
<p><b>IDDecoyProbability</b> -- Estimates peptide probabilities using a decoy search strategy.</p>
<p><b>IDExtractor</b> -- Extracts 'n' peptides randomly or best 'n' from idXML files.</p>
<p><b>IDFileConverter</b> -- Converts identification engine file formats.</p>
<p><b>IDFilter</b> -- Filters results from protein or peptide identification engines based on different criteria.</p>
<p><b>IDMapper</b> -- Assigns protein/peptide identifications to features or consensus features.</p>
<p><b>IDMassAccuracy</b> -- Calculates a distribution of the mass error from given mass spectra and IDs.</p>
<p><b>IDMerger</b> -- Merges several protein/peptide identification files into one file.</p>
<p><b>IDPosteriorErrorProbability</b> -- Estimates probabilities for incorrectly assigned peptide sequences and a set of search engine scores using a mixture model.</p>
<p><b>IDRTCalibration</b> -- Can be used to calibrate RTs of peptide hits linearly to standards.</p>
<p><b>IDRipper</b> -- Split protein/peptide identification file into several files according to annotated file origin.</p>
<p><b>IDScoreSwitcher</b> -- Switches between different scores of peptide or protein hits in identification data.</p>
<p><b>IDSplitter</b> -- Splits protein/peptide identifications off of annotated data files.</p>
<p><b>INIFileEditor</b> -- An editor for OpenMS configuration files.</p>
<p><b>INIUpdater</b> -- Update INI and TOPPAS files to new OpenMS version.</p>
<p><b>ImageCreator</b> -- Transforms an LC-MS map into an image.</p>
<p><b>InclusionExclusionListCreator</b> -- Creates inclusion and/or exclusion lists.</p>
<p><b>InspectAdapter</b> -- Annotates MS/MS spectra using Inspect.</p>
<p><b>InternalCalibration</b> -- Applies an internal mass recalibration.</p>
<p><b>IsobaricAnalyzer</b> -- Calculates isobaric quantitative values for peptides.</p>
<p><b>LabeledEval</b> -- Evaluation tool for isotope-labeled quantitation experiments.</p>
<p><b>LuciphorAdapter</b> -- Modification site localisation using LuciPHOr2.</p>
<p><b>MRMMapper</b> -- MRMMapper maps measured chromatograms (mzML) and the transitions used (TraML).</p>
<p><b>MRMPairFinder</b> -- Util which can be used to evaluate labeled pair ratios on MRM features.</p>
<p><b>MRMTransitionGroupPicker</b> -- Picks peaks in SRM/MRM chromatograms.</p>
<p><b>MSFraggerAdapter</b> -- Peptide Identification with MSFragger.</p>
<p><b>MSGFPlusAdapter</b> -- MS/MS database search using MS-GF+.</p>
<p><b>MSSimulator</b> -- A highly configurable simulator for mass spectrometry experiments.</p>
<p><b>MSstatsConverter</b> -- Converter to input for MSstats.</p>
<p><b>MaRaClusterAdapter</b> -- Facilitate input to MaRaCluster and reintegrate.</p>
<p><b>MapAlignerIdentification</b> -- Corrects retention time distortions between maps based on common peptide identifications.</p>
<p><b>MapAlignerPoseClustering</b> -- Corrects retention time distortions between maps using a pose clustering approach.</p>
<p><b>MapAlignerSpectrum</b> -- Corrects retention time distortions between maps by spectrum alignment.</p>
<p><b>MapAlignerTreeGuided</b> -- Tree guided correction of retention time distortions between maps.</p>
<p><b>MapNormalizer</b> -- Normalizes peak intensities in an MS run.</p>
<p><b>MapRTTransformer</b> -- Applies retention time transformations to maps.</p>
<p><b>MapStatistics</b> -- Extract extended statistics on the features of a map for quality control.</p>
<p><b>MascotAdapter</b> -- Annotates MS/MS spectra using Mascot.</p>
<p><b>MascotAdapterOnline</b> -- Annotates MS/MS spectra using Mascot.</p>
<p><b>MassCalculator</b> -- Calculates masses and mass-to-charge ratios of peptide sequences.</p>
<p><b>MassTraceExtractor</b> -- Detects mass traces in centroided LC-MS data.</p>
<p><b>MetaProSIP</b> -- Performs proteinSIP on peptide features for elemental flux analysis.</p>
<p><b>MetaboliteAdductDecharger</b> -- Decharges and merges different feature charge variants of the same metabolite.</p>
<p><b>MetaboliteSpectralMatcher</b> -- Perform a spectral library search.</p>
<p><b>MultiplexResolver</b> -- Completes peptide multiplets and resolves conflicts within them.</p>
<p><b>MyriMatchAdapter</b> -- Annotates MS/MS spectra using MyriMatch.</p>
<p><b>MzMLSplitter</b> -- Splits an mzML file into multiple parts.</p>
<p><b>MzTabExporter</b> -- Exports various XML formats to an mzTab file.</p>
<p><b>NoiseFilterGaussian</b> -- Removes noise from profile spectra by using Gaussian filter (on uniform as well as non-uniform data).</p>
<p><b>NoiseFilterSGolay</b> -- Removes noise from profile spectra by using a Savitzky Golay filter. Requires uniform (equidistant) data.</p>
<p><b>NovorAdapter</b> -- Template for Tool creation.</p>
<p><b>NucleicAcidSearchEngine</b> -- Annotate nucleic acid identifications to MS/MS spectra.</p>
<p><b>OMSSAAdapter</b> -- Annotates MS/MS spectra using OMSSA.</p>

<p><b>OpenPepXL</b> -- Tool for protein-protein cross-linking identification using labeled linkers.</p>
<p><b>OpenPepXLLF</b> -- Tool for protein-protein cross linking with label-free linkers.</p>
<p><b>OpenSwathAnalyzer</b> -- Picks peaks and finds features in an SWATH-MS or SRM experiment.</p>
<p><b>OpenSwathAssayGenerator</b> -- Generates assays according to different models for a specific TraML.</p>
<p><b>OpenSwathChromatogramExtractor</b> -- Extract chromatograms (XIC) from a MS2 map file.</p>
<p><b>OpenSwathConfidenceScoring</b> -- Compute confidence scores for OpenSwath results.</p>
<p><b>OpenSwathDIAPreScoring</b> -- Scoring spectra using the DIA scores.</p>
<p><b>OpenSwathDecoyGenerator</b> -- Generates decoys according to different models for a specific TraML.</p>
<p><b>OpenSwathFeatureXMLToTSV</b> -- Converts a featureXML to a mProphet tsv.</p>
<p><b>OpenSwathFileSplitter</b> -- Splits SWATH files into n files, each containing one window.</p>
<p><b>OpenSwathMzMLFileCacher</b> -- This tool caches the spectra and chromatogram data of an mzML to disk.</p>
<p><b>OpenSwathRTNormalizer</b> -- This tool will take a description of RT peptides and their normalized retention time to write out a transformation file on how to transform the RT space into the normalized space.</p>
<p><b>OpenSwathRewriteToFeatureXML</b> -- Combines featureXML and mProphet tsv to FDR filtered featureXML.</p>
<p><b>OpenSwathWorkflow</b> -- Complete workflow to run OpenSWATH.</p>
<p><b>PSMFeatureExtractor</b> -- Computes extra features for each input PSM.</p>
<p><b>PTModel</b> -- Trains a model for the prediction of proteotypic peptides from a training set.</p>
<p><b>PTPredict</b> -- predicts the likelihood of peptides to be proteotypic via svm_model which is trained by PTModel.</p>
<p><b>PeakPickerHiRes</b> -- Finds mass spectrometric peaks in profile mass spectra.</p>
<p><b>PeakPickerIterative</b> -- Finds mass spectrometric peaks in profile mass spectra.</p>
<p><b>PeakPickerWavelet</b> -- Finds mass spectrometric peaks in profile mass spectra.</p>
<p><b>PepNovoAdapter</b> -- Adapter to PepNovo supporting all PepNovo command line parameters. The results are converted from the PepNovo text outfile format into the idXML format.</p>
<p><b>PeptideIndexer</b> -- Refreshes the protein references for all peptide hits.</p>
<p><b>PercolatorAdapter</b> -- Facilitate input to Percolator and reintegrate.</p>
<p><b>PhosphoScoring</b> -- Scores potential phosphorylation sites in order to localize the most probable sites.</p>
<p><b>PrecursorIonSelector</b> -- PrecursorIonSelector.</p>
<p><b>PrecursorMassCorrector</b> -- Corrects the precursor entries of MS/MS spectra, by using MS1 information.</p>
<p><b>ProteinInference</b> -- Protein inference based on an aggregation of the scores of the identified peptides.</p>
<p><b>ProteinQuantifier</b> -- Compute peptide and protein abundances.</p>
<p><b>ProteinResolver</b> -- protein inference.</p>
<p><b>ProteomicsLFQ</b> -- A standard proteomics LFQ pipeline.</p>
<p><b>QCCalculator</b> -- Calculates basic quality parameters from MS experiments and subsequent analysis data as identification or feature detection.</p>
<p><b>QCEmbedder</b> -- Attaches a table or an image to a given qc parameter.</p>
<p><b>QCExporter</b> -- Will extract several qp from several run/sets in a tabular format.</p>
<p><b>QCExtractor</b> -- Extracts a table attachment to a given qc parameter.</p>
<p><b>QCImporter</b> -- Imports tables with quality control parameters into qcml files.</p>
<p><b>QCMerger</b> -- Merges two qcml files together.</p>
<p><b>QCShrinker</b> -- This application is used to remove the verbose table attachments from a qcml file that are not needed anymore, e.g. for a final report.</p>
<p><b>QualityControl</b> -- Computes various QC metrics from many possible input files (only the consensusXML is required). The more optional files you provide, the more metrics you get.</p>
<p><b>RNADigestor</b> -- Digests an RNA sequence database in-silico.</p>
<p><b>RNAMassCalculator</b> -- Calculates masses, mass-to-charge ratios and sum formulas of RNA sequences.</p>
<p><b>RNPxlSearch</b> -- Annotate RNA/DNA-peptide cross-links in MS/MS spectra.</p>
<p><b>RNPxlXICFilter</b> -- Remove MS2 spectra from treatment based on the fold change between control and treatment.</p>
<p><b>RTEvaluation</b> -- Application that evaluates TPs (true positives), TNs, FPs, and FNs for an idXML file with predicted RTs.</p>
<p><b>RTModel</b> -- Trains a model for the retention time prediction of peptides from a training set.</p>
<p><b>RTPredict</b> -- Predicts retention times for peptides using a model trained by RTModel.</p>
<p><b>Resampler</b> -- Transforms an LC/MS map into a resampled map or a PNG image.</p>
<p><b>SeedListGenerator</b> -- Generates seed lists for feature detection.</p>
<p><b>SemanticValidator</b> -- SemanticValidator for semantically validating certain XML files.</p>
<p><b>SequenceCoverageCalculator</b> -- Prints information about idXML files.</p>
<p><b>SimpleSearchEngine</b> -- Annotates MS/MS spectra using SimpleSearchEngine.</p>
<p><b>SiriusAdapter</b> -- Tool for metabolite identification using single and tandem mass spectrometry.</p>
<p><b>SpecLibCreator</b> -- Creates an MSP formatted spectral library.</p>
<p><b>SpecLibSearcher</b> -- Identifies peptide MS/MS spectra by spectral matching with a searchable spectral library.</p>
<p><b>SpectraFilterBernNorm</b> -- Applies thresholdfilter to peak spectra.</p>
<p><b>SpectraFilterMarkerMower</b> -- Applies thresholdfilter to peak spectra.</p>
<p><b>SpectraFilterNLargest</b> -- Applies thresholdfilter to peak spectra.</p>
<p><b>SpectraFilterNormalizer</b> -- Normalizes intensity of peak spectra.</p>
<p><b>SpectraFilterParentPeakMower</b> -- Applies thresholdfilter to peak spectra.</p>
<p><b>SpectraFilterScaler</b> -- Applies thresholdfilter to peak spectra.</p>
<p><b>SpectraFilterSqrtMower</b> -- Applies thresholdfilter to peak spectra.</p>
<p><b>SpectraFilterThresholdMower</b> -- Applies thresholdfilter to peak spectra.</p>
<p><b>SpectraFilterWindowMower</b> -- Applies thresholdfilter to peak spectra.</p>
<p><b>SpectraMerger</b> -- Merges spectra (each MS level separately), increasing S/N ratios.</p>
<p><b>SpectraSTSearchAdapter</b> -- Interface to the SEARCH Mode of the SpectraST executable.</p>
<p><b>StaticModification</b> -- Applies a set of modifications to all PeptideIDs in an idXML file.</p>
<p><b>SvmTheoreticalSpectrumGeneratorTrainer</b> -- Trainer for SVM models as input for SvmTheoreticalSpectrumGenerator.</p>
<p><b>SwathWizard</b> -- An assistant for Swath-Analysis.</p>
<p><b>TICCalculator</b> -- Calculates the TIC from a mass spectrometric raw file (useful for benchmarking).</p>
<p><b>TOFCalibration</b> -- Applies time of flight calibration.</p>
<p><b>TOPPAS</b> -- An assistant for GUI-driven TOPP workflow design.</p>
<p><b>TOPPView</b> -- A viewer for mass spectrometry data.</p>
<p><b>TargetedFileConverter</b> -- Converts different transition files for targeted proteomics / metabolomics analysis.</p>
<p><b>TextExporter</b> -- Exports various XML formats to a text file.</p>
<p><b>TransformationEvaluation</b> -- Applies a transformation to a range of values.</p>
<p><b>XFDR</b> -- Calculates false discovery rate estimates on crosslink identifications.</p>
<p><b>XMLValidator</b> -- Validates XML files against an XSD schema.</p>
<p><b>XTandemAdapter</b> -- Annotates MS/MS spectra using X! Tandem.</p>

 <h2>BIBLIOGRAPHICAL REFERENCE TO BE CITED</h2>
<p>Marc Sturm, Andreas Bertsch, Clemens Gröpl, Andreas Hildebrandt, Rene Hussong, Eva Lange, Nico Pfeifer, Ole Schulz-Trieglaff, Alexandra Zerck, Knut Reinert, and Oliver Kohlbacher (2008) OpenMS – an Open-Source Software Framework for Mass Spectrometry. <i> BMC</i> <i>Bioinformatics</i>, 9:163. doi:10.1186/1471-2105-9-163.</p>
 <h2>SEE ALSO</h2>
<p><b>libopenms</b>(3), <b>openms-common</b>(7), <b>openms</b>(7), <b>openms-doc</b>(7).</p>
<p>The program is documented fully in the <i>Tutorials</i>, that are packaged in openms-doc.</p>
 <h2>AUTHOR</h2>
<p>This manual page was written by Filippo Rusconi &lt;lopippo@debian.org&gt;. Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 3, published by the Free Software Foundation.</p>
<p> <br/> On a Debian system the complete text of the GNU General Public License version 3 can be found in the file `<i>/usr/share/common-licenses/GPL-3</i>'.</p>
