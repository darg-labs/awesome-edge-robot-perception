<p align="center"><img src="assets/banner.svg" alt="awesome-edge-robot-perception: Real-time robot perception on CPUs and embedded hardware. A camera on a small CPU board scans a point cloud in its view and boxes a detected object." width="100%"></p>

# Awesome Edge Robot Perception

**A curated list of open source libraries, inference runtimes, labelling tools, datasets and papers for real-time robot perception on CPUs and embedded hardware.**

[![Awesome](https://awesome.re/badge.svg)](https://awesome.re) [![Links](https://github.com/darg-labs/awesome-edge-robot-perception/actions/workflows/links.yml/badge.svg)](https://github.com/darg-labs/awesome-edge-robot-perception/actions/workflows/links.yml)

[Contents](#contents) · [Disclosure](#disclosure) · [Contributing](#contributing) · [Suggest an entry](https://github.com/darg-labs/awesome-edge-robot-perception/issues/new?template=new-entry.yml) · [Discussions](https://github.com/orgs/darg-labs/discussions) · [Data (CSV)](data/corpus.csv)

**Part of the Darg Labs physical-AI corpus.** The other six lists: [Robot foundation models](https://github.com/darg-labs/awesome-robot-foundation-models) · [Robot learning environments](https://github.com/darg-labs/awesome-robot-learning-environments) · [Robot safety](https://github.com/darg-labs/awesome-robot-safety) · [Spatial agent simulation](https://github.com/darg-labs/awesome-spatial-agent-simulation) · [Industrial AI](https://github.com/darg-labs/awesome-industrial-ai) · [Warehouse simulation](https://github.com/darg-labs/awesome-warehouse-simulation).

A robot has to work out where it is and what is around it from cameras, depth sensors, LiDAR, event cameras and touch, and it usually has to do so on a small computer with a fixed power budget. **Visual place recognition** tells a robot that it has been somewhere before, which closes loops in **SLAM and odometry** pipelines that track its pose from cameras, inertial sensors or LiDAR. **Point-cloud and mapping libraries** turn range data into maps a planner can use. **Event cameras** report per-pixel brightness changes with microsecond latency, and **tactile sensors** measure contact. Learned models for depth, features and detection are deployed through **edge inference runtimes** that target CPUs, mobile GPUs and NPUs. This list collects open projects in each of these areas, together with calibration and labelling tools, public datasets (several of which carry non-commercial licences) and the papers behind them.

Entries are ordered alphabetically within each section. Licence notes are given where a project or dataset is not under an OSI-approved licence. A machine-readable copy of the list, with GitHub metadata, is in [data/corpus.csv](data/corpus.csv).

**Legend.** Notes in brackets at the end of an entry:

| Note | Meaning |
|---|---|
| *(maintained by the list authors)* | A Darg Labs project or list; see [Disclosure](#disclosure). |
| *(archived)* | The repository is read-only; it is kept as a reference work. |
| *non-commercial* | The code, weights or data may not be used commercially. Check the terms before use. |
| *no licence file* | The repository has no licence file, so reuse rights are unclear; ask the authors. |
| *AGPL-3.0, GPL, LGPL* | Copyleft licences: derived works, and for the AGPL network use, must be shared under the same licence. |
| *CC BY, CC BY-SA* | Dataset licences that allow commercial use with attribution (and, for SA, share-alike). |

## Contents

- [Core libraries](#core-libraries)
- [Visual place recognition and loop closure](#visual-place-recognition-and-loop-closure)
- [Local features and matching](#local-features-and-matching)
- [Visual and visual-inertial SLAM and odometry](#visual-and-visual-inertial-slam-and-odometry)
- [LiDAR odometry and mapping](#lidar-odometry-and-mapping)
- [Point clouds and 3D mapping](#point-clouds-and-3d-mapping)
- [Event cameras](#event-cameras)
- [Depth, stereo and range sensors](#depth-stereo-and-range-sensors)
- [Tactile sensing](#tactile-sensing)
- [Calibration and fiducials](#calibration-and-fiducials)
- [Edge inference runtimes](#edge-inference-runtimes)
- [Model conversion and optimisation](#model-conversion-and-optimisation)
- [Perception models for edge devices](#perception-models-for-edge-devices)
- [Annotation and labelling](#annotation-and-labelling)
- [Logging, visualisation and evaluation](#logging-visualisation-and-evaluation)
- [Benchmarks and datasets](#benchmarks-and-datasets)
- [Papers](#papers)
- [Related lists](#related-lists)

## Core libraries

*General libraries for geometry, optimisation and image processing that most perception stacks build on.*

- [Ceres Solver](https://github.com/ceres-solver/ceres-solver) - C++ library for modelling and solving large non-linear least-squares problems, used for bundle adjustment, pose-graph optimisation and calibration.
- [GTSAM](https://github.com/borglab/gtsam) - C++ library with Python bindings for smoothing and mapping with factor graphs, including IMU preintegration and incremental solvers.
- [Kornia](https://github.com/kornia/kornia) - Differentiable computer-vision library for PyTorch with image transforms, epipolar geometry, feature detection and matching.
- [OpenCV](https://github.com/opencv/opencv) - Computer-vision library with image processing, camera calibration, stereo matching, feature detection, fiducial markers and a DNN inference module.

## Visual place recognition and loop closure

*Methods that recognise a previously visited place, used to close loops in SLAM.*

- [AnyLoc](https://github.com/AnyLoc/AnyLoc) - Place recognition method that aggregates dense features from self-supervised foundation models such as DINOv2 without place-recognition-specific training.
- [BoQ](https://github.com/amaralibey/Bag-of-Queries) - Place recognition model that learns a bag of global queries which cross-attend to local image features to form a global descriptor.
- [DBoW2](https://github.com/dorian3d/DBoW2) - C++ bag-of-words library that converts images into visual-word vectors for fast image retrieval and loop detection, used by ORB-SLAM.
- [DBoW3](https://github.com/rmsalinas/DBow3) - Bag-of-words library derived from DBoW2, with binary vocabulary files, support for several descriptor types and OpenCV 3 and later.
- [FBoW](https://github.com/rmsalinas/fbow) - Bag-of-words library compatible with DBoW2 and DBoW3 vocabularies that uses SSE and AVX instructions to speed up loading and image transformation.
- [hloc](https://github.com/cvg/Hierarchical-Localization) - Toolbox for 6-DoF visual localisation that combines global image retrieval with local feature matching and structure-from-motion.
- [MapClosures](https://github.com/PRBonn/MapClosures) - LiDAR loop-closure detection that matches bird's-eye-view density images of local point-cloud maps.
- [MixVPR](https://github.com/amaralibey/MixVPR) - Place recognition model that mixes backbone feature maps with stacked MLP blocks to produce a compact global descriptor (no licence file).
- [NetVLAD](https://github.com/Relja/netvlad) - MATLAB reference implementation of the NetVLAD aggregation layer and weakly supervised training for place recognition.
- [SALAD](https://github.com/serizba/salad) - Place recognition model that aggregates fine-tuned DINOv2 features into a global descriptor with optimal transport.
- [Scan Context](https://github.com/gisbi-kim/scancontext) - Global descriptor for 3D LiDAR scans used for place recognition and loop detection, with C++, MATLAB and Python code (CC BY-NC-SA 4.0, non-commercial).
- [VPR-Bench](https://github.com/MubarizZaffar/VPR-Bench) - Evaluation framework for visual place recognition methods across many datasets, with quantified viewpoint and appearance change.

## Local features and matching

*Keypoint detectors, descriptors and matchers for finding correspondences between images.*

- [LightGlue](https://github.com/cvg/LightGlue) - Learned local-feature matcher that adapts its depth and width to the difficulty of each image pair, with SuperPoint, DISK and ALIKED features.
- [LoFTR](https://github.com/zju3dv/LoFTR) - Detector-free matcher that produces semi-dense correspondences between two images with a transformer.
- [SuperGlue](https://github.com/magicleap/SuperGluePretrainedNetwork) - Pretrained graph neural network that matches SuperPoint keypoints between image pairs (academic non-commercial research licence).
- [SuperPoint](https://github.com/rpautrat/SuperPoint) - Open reimplementation of the self-supervised SuperPoint keypoint detector and descriptor, with training code and pretrained weights.
- [XFeat](https://github.com/verlab/accelerated_features) - Lightweight keypoint detector and descriptor designed for real-time use on CPUs and embedded devices, with sparse and semi-dense matching.

## Visual and visual-inertial SLAM and odometry

*Systems that track a camera's pose, with or without an IMU, and build a map.*

- [AirSLAM](https://github.com/sair-lab/AirSLAM) - Point-and-line visual SLAM system for changing illumination, with learned feature detection and matching accelerated by TensorRT.
- [Basalt](https://gitlab.com/VladyslavUsenko/basalt) - Visual-inertial odometry and mapping with non-linear factor recovery, plus calibration tools for cameras and IMUs.
- [DROID-SLAM](https://github.com/princeton-vl/DROID-SLAM) - Deep visual SLAM for monocular, stereo and RGB-D cameras built on recurrent updates through a dense bundle-adjustment layer.
- [DSO](https://github.com/JakobEngel/dso) - Direct Sparse Odometry, a monocular visual odometry method that minimises photometric error over a sparse set of points.
- [isaac_ros_visual_slam](https://github.com/NVIDIA-ISAAC-ROS/isaac_ros_visual_slam) - ROS 2 package that runs NVIDIA's GPU-accelerated cuVSLAM stereo visual-inertial odometry and SLAM on Jetson and other NVIDIA GPUs.
- [Kimera-VIO](https://github.com/MIT-SPARK/Kimera-VIO) - Visual-inertial odometry with pose-graph loop closure and real-time 3D mesh generation, part of the Kimera library.
- [OKVIS2](https://github.com/ethz-mrl/okvis2) - Keyframe-based visual-inertial SLAM with loop closure and support for multiple cameras, the successor to OKVIS.
- [OpenVINS](https://github.com/rpng/open_vins) - Filter-based visual-inertial estimation platform built on the MSCKF, with online calibration, a simulator and evaluation tools.
- [ORB-SLAM3](https://github.com/UZ-SLAMLab/ORB_SLAM3) - Visual, visual-inertial and multi-map SLAM library for monocular, stereo and RGB-D cameras with pinhole and fisheye lens models.
- [RTAB-Map](https://github.com/introlab/rtabmap) - Graph-based RGB-D, stereo and LiDAR SLAM with appearance-based loop closure and memory management for long-term online mapping.
- [stella_vslam](https://github.com/stella-cv/stella_vslam) - Visual SLAM library for monocular, stereo and RGB-D cameras with perspective, fisheye and equirectangular models, continued from OpenVSLAM.
- [VINS-Fusion](https://github.com/HKUST-Aerial-Robotics/VINS-Fusion) - Optimisation-based state estimator for monocular-inertial, stereo and stereo-inertial setups, with loop closure and GPS fusion.

## LiDAR odometry and mapping

*Odometry and SLAM pipelines for laser scanners.*

- [Cartographer](https://github.com/cartographer-project/cartographer) - Real-time 2D and 3D SLAM library for laser scanners and IMUs with submap-based loop closure.
- [FAST-LIO2](https://github.com/hku-mars/FAST_LIO) - LiDAR-inertial odometry that registers raw points to the map through an iterated Kalman filter and an incremental k-d tree.
- [FAST-LIVO2](https://github.com/hku-mars/FAST-LIVO2) - Direct LiDAR-inertial-visual odometry that fuses all three sensors in an error-state iterated Kalman filter.
- [GLIM](https://github.com/koide3/glim) - Range-based 3D mapping framework that minimises multi-scan registration error on factor graphs, with optional GPU acceleration and interactive map correction.
- [KISS-ICP](https://github.com/PRBonn/kiss-icp) - LiDAR odometry pipeline built on point-to-point ICP with adaptive thresholds, designed to work across sensors with few parameters.
- [LIO-SAM](https://github.com/TixiaoShan/LIO-SAM) - Tightly coupled LiDAR-inertial odometry via smoothing and mapping on a factor graph, with GPS and loop-closure factors.
- [Point-LIO](https://github.com/hku-mars/Point-LIO) - LiDAR-inertial odometry that updates the state at each individual point, aimed at high-bandwidth estimation under aggressive motion.
- [SLAM Toolbox](https://github.com/SteveMacenski/slam_toolbox) - 2D laser SLAM for ROS with lifelong mapping, localisation in existing maps and map merging.

## Point clouds and 3D mapping

*Libraries for processing range data and building volumetric maps.*

- [Bonxai](https://github.com/facontidavide/Bonxai) - C++ library for sparse, unbounded hierarchical voxel grids that store volumetric data in a fraction of the memory of a dense grid.
- [nvblox](https://github.com/nvidia-isaac/nvblox) - GPU-accelerated reconstruction of TSDF, ESDF and mesh maps from depth images and LiDAR for robot navigation.
- [OctoMap](https://github.com/OctoMap/octomap) - Probabilistic 3D occupancy mapping library based on octrees (BSD; the octovis viewer is GPL).
- [Open3D](https://github.com/isl-org/Open3D) - C++ and Python library for 3D data processing, with point-cloud registration, RGB-D integration, surface reconstruction and visualisation.
- [OpenPCDet](https://github.com/open-mmlab/OpenPCDet) - PyTorch toolbox for LiDAR-based 3D object detection with many detector implementations and dataset loaders.
- [Patchwork++](https://github.com/url-kaist/patchwork-plusplus) - Ground segmentation for 3D LiDAR scans that adapts to uneven terrain, with C++, Python and ROS interfaces.
- [PCL](https://github.com/PointCloudLibrary/pcl) - Point Cloud Library, a C++ library for filtering, feature estimation, registration, segmentation and surface reconstruction of point clouds.
- [small_gicp](https://github.com/koide3/small_gicp) - Header-only C++ library with Python bindings for parallel point-cloud registration with ICP, GICP and VGICP.
- [TEASER++](https://github.com/MIT-SPARK/TEASER-plusplus) - Certifiable point-cloud registration library that is robust to large fractions of outlier correspondences.
- [wavemap](https://github.com/ethz-asl/wavemap) - Hierarchical multi-resolution volumetric occupancy mapping that uses Haar wavelet compression to reduce memory use.

## Event cameras

*Drivers, simulators and algorithms for cameras that report per-pixel brightness changes.*

- [dv-processing](https://gitlab.com/inivation/dv/dv-processing) - C++ and Python library from iniVation with event-stream data structures, filters, accumulators, camera input and file I/O.
- [E2VID](https://github.com/uzh-rpg/rpg_e2vid) - Recurrent network that reconstructs intensity video from an event stream.
- [ESIM](https://github.com/uzh-rpg/rpg_esim) - Event camera simulator that renders synthetic events, frames and IMU data from 3D scenes and camera trajectories.
- [ESVO](https://github.com/HKUST-Aerial-Robotics/ESVO) - Event-based stereo visual odometry with parallel tracking and mapping from time surfaces.
- [metavision_driver](https://github.com/ros-event-camera/metavision_driver) - ROS and ROS 2 driver for event cameras supported by the OpenEB and Metavision SDK.
- [OpenEB](https://github.com/prophesee-ai/openeb) - Open source base of Prophesee's Metavision SDK, with a camera hardware abstraction layer, event file formats, core algorithms and Python bindings.
- [rpg_dvs_ros](https://github.com/uzh-rpg/rpg_dvs_ros) - ROS drivers, message types and calibration tools for DVS and DAVIS event cameras.
- [RVT](https://github.com/uzh-rpg/RVT) - Recurrent vision transformers for object detection with event cameras.
- [Tonic](https://github.com/neuromorphs/tonic) - Python package for downloading event-based datasets and applying event transforms, in the style of torchvision.

## Depth, stereo and range sensors

*SDKs for depth cameras and LiDARs, and models that estimate depth from images.*

- [Depth Anything V2](https://github.com/DepthAnything/Depth-Anything-V2) - Monocular depth estimation models from small to giant (the small model is Apache-2.0; base, large and giant models are CC BY-NC 4.0, non-commercial).
- [DepthAI Core](https://github.com/luxonis/depthai-core) - C++ library with Python bindings for Luxonis OAK cameras, which run stereo depth and neural networks on the device.
- [FoundationStereo](https://github.com/NVlabs/FoundationStereo) - Stereo matching model trained on large synthetic data for zero-shot disparity estimation (NVIDIA licence, non-commercial research use only).
- [librealsense](https://github.com/realsenseai/librealsense) - Cross-platform SDK for RealSense depth cameras, with streaming, recording, depth post-processing and wrappers for several languages.
- [Livox-SDK2](https://github.com/Livox-SDK/Livox-SDK2) - Driver library for receiving point clouds from and controlling Livox HAP and Mid-360 LiDARs.
- [MiDaS](https://github.com/isl-org/MiDaS) - Monocular relative depth estimation models trained on mixed datasets, including small models for embedded use (archived).
- [Orbbec SDK v2](https://github.com/orbbec/OrbbecSDK_v2) - Open source SDK for Orbbec structured-light, stereo and time-of-flight depth cameras.
- [Ouster SDK](https://github.com/ouster-lidar/ouster-sdk) - C++ and Python SDK for Ouster LiDAR sensors with recording, visualisation and point-cloud processing tools.
- [RAFT-Stereo](https://github.com/princeton-vl/RAFT-Stereo) - Stereo matching network that iteratively refines disparity with multi-level recurrent units, including a faster real-time variant.

## Tactile sensing

*Sensors, drivers and simulators for touch.*

- [9DTact](https://github.com/linchangyi1/9DTact) - Open hardware design and code for a compact vision-based tactile sensor that reconstructs 3D contact shape and estimates 6D force.
- [GelSight robotics SDK](https://github.com/gelsightinc/gsrobotics) - Python code for GelSight Mini tactile sensors covering live view, recording, depth estimation, point clouds and marker tracking.
- [ReSkin](https://github.com/raunaqbhirangi/reskin_sensor) - Python library for reading data from ReSkin magnetic tactile skins, with blocking and background collection modes.
- [Taccel](https://github.com/Taccel-Simulator/Taccel) - GPU simulator for vision-based tactile sensors that runs many sensors and robots in parallel.
- [TACTO](https://github.com/facebookresearch/tacto) - Simulator for vision-based tactile sensors such as DIGIT and OmniTact, rendered with PyBullet and pyrender (archived).
- [Taxim](https://github.com/Robo-Touch/Taxim) - Example-based optical and marker-motion simulation model for GelSight tactile sensors.

## Calibration and fiducials

*Tools for calibrating cameras, IMUs and LiDARs, and for detecting fiducial markers.*

- [allan_variance_ros](https://github.com/ori-drs/allan_variance_ros) - ROS tool that computes Allan deviation plots from IMU recordings to estimate noise parameters for visual-inertial estimators.
- [AprilTag](https://github.com/AprilRobotics/apriltag) - C library for detecting AprilTag fiducial markers and estimating their pose, with no external dependencies.
- [direct_visual_lidar_calibration](https://github.com/koide3/direct_visual_lidar_calibration) - Target-less camera-LiDAR extrinsic calibration that aligns images with dense point clouds by mutual information.
- [Kalibr](https://github.com/ethz-asl/kalibr) - Toolbox for multi-camera intrinsic and extrinsic calibration, camera-IMU spatial and temporal calibration, and rolling-shutter calibration.
- [SensorsCalibration](https://github.com/PJLab-ADG/SensorsCalibration) - Toolbox of target-based and target-less calibration tools for cameras, LiDARs, radars and IMUs on vehicles.

## Edge inference runtimes

*Runtimes that execute trained models on CPUs, mobile GPUs, NPUs and microcontrollers.*

- [ExecuTorch](https://github.com/pytorch/executorch) - PyTorch's runtime for on-device inference on mobile, embedded and microcontroller targets, with CPU, GPU and NPU back ends.
- [HailoRT](https://github.com/hailo-ai/hailort) - Runtime library, Python bindings and command-line tool for Hailo AI accelerators (MIT; the GStreamer plugin is LGPL-2.1).
- [LiteRT](https://github.com/google-ai-edge/LiteRT) - Google's on-device inference runtime, the successor to TensorFlow Lite, with CPU, GPU and NPU delegates.
- [MNN](https://github.com/alibaba/MNN) - Lightweight inference engine for mobile and embedded devices with CPU, GPU and NPU back ends and model conversion tools.
- [ncnn](https://github.com/Tencent/ncnn) - Neural-network inference framework for mobile and embedded platforms with no third-party dependencies, optimised for ARM CPUs and Vulkan GPUs.
- [ONNX Runtime](https://github.com/microsoft/onnxruntime) - Cross-platform inference engine for ONNX models with execution providers for CPUs, GPUs and NPUs, including ARM targets.
- [OpenVINO](https://github.com/openvinotoolkit/openvino) - Toolkit for optimising and running inference on Intel CPUs, integrated GPUs and NPUs, with converters from common frameworks.
- [TensorFlow Lite Micro](https://github.com/tensorflow/tflite-micro) - Inference runtime for running models on microcontrollers and DSPs with a few hundred kilobytes of memory.
- [TensorRT](https://github.com/NVIDIA/TensorRT) - Open source components of NVIDIA TensorRT, including plugins, the ONNX parser and samples; the core inference library for NVIDIA GPUs and Jetson is distributed separately.
- [TVM](https://github.com/apache/tvm) - Machine-learning compiler framework that compiles models for CPUs, GPUs and accelerators.
- [XNNPACK](https://github.com/google/XNNPACK) - Library of optimised neural-network operators for ARM, x86, WebAssembly and RISC-V CPUs, used as a back end by several runtimes.

## Model conversion and optimisation

*Tools for converting, quantising and slimming models for deployment.*

- [jetson-inference](https://github.com/dusty-nv/jetson-inference) - Guide and library for deploying image classification, detection, segmentation and pose models with TensorRT on NVIDIA Jetson.
- [Model Optimizer](https://github.com/NVIDIA/Model-Optimizer) - NVIDIA library for quantisation, pruning, distillation and sparsity that prepares models for TensorRT and other deployment frameworks.
- [NNCF](https://github.com/openvinotoolkit/nncf) - Neural Network Compression Framework for post-training quantisation, quantisation-aware training and pruning for OpenVINO inference.
- [onnx2tf](https://github.com/PINTO0309/onnx2tf) - Tool that converts ONNX models to LiteRT, TensorFlow and other formats while converting the channel layout.
- [onnxsim](https://github.com/onnxsim/onnxsim) - ONNX simplifier that folds constants and removes redundant operators to produce smaller graphs for deployment.
- [PINTO_model_zoo](https://github.com/PINTO0309/PINTO_model_zoo) - Collection of models converted between frameworks such as TensorFlow, LiteRT, ONNX, OpenVINO and TensorRT, with quantised variants (models keep their original licences).

## Perception models for edge devices

*Detection, segmentation and pose models and pipelines sized for on-device use.*

- [aumrie](https://github.com/darg-labs/aumrie) - Kitchen and pantry perception that runs a pose trigger and a local open vision-language model on CPU to log items taken from and put back at a fridge or pantry door and keep a live inventory; an early prototype with no accuracy evaluation yet (maintained by the list authors).
- [D-FINE](https://github.com/Peterande/D-FINE) - Real-time DETR-style object detector that refines boxes as fine-grained probability distributions.
- [MediaPipe](https://github.com/google-ai-edge/mediapipe) - Cross-platform framework and ready-made on-device solutions for face, hand and pose landmarks, object detection and segmentation.
- [MobileSAM](https://github.com/ChaoningZhang/MobileSAM) - Segment Anything model with a distilled lightweight image encoder for mobile and CPU inference.
- [RT-DETR](https://github.com/lyuwenyu/RT-DETR) - Real-time end-to-end transformer object detector with PyTorch and PaddlePaddle implementations.
- [Ultralytics YOLO](https://github.com/ultralytics/ultralytics) - Python package for training and exporting YOLO models for detection, segmentation, pose and tracking to ONNX, TensorRT, OpenVINO, LiteRT and other formats (AGPL-3.0).
- [YOLOX](https://github.com/Megvii-BaseDetection/YOLOX) - Anchor-free YOLO object detector with deployment examples for ONNX Runtime, TensorRT, ncnn and OpenVINO.

## Annotation and labelling

*Tools for labelling images, video and point clouds.*

- [CVAT](https://github.com/cvat-ai/cvat) - Web-based annotation tool for images, video and 3D point clouds, with tracking, model-assisted labelling and many export formats.
- [Datumaro](https://github.com/open-edge-platform/datumaro) - Dataset management framework for converting, filtering, merging and validating annotated computer-vision datasets.
- [FiftyOne](https://github.com/voxel51/fiftyone) - Python toolkit and app for browsing, curating and evaluating image, video and 3D datasets and model predictions.
- [Label Studio](https://github.com/HumanSignal/label-studio) - Multi-type data labelling tool for images, video, audio, text and time series, with configurable labelling interfaces.
- [labelCloud](https://github.com/ch-sa/labelCloud) - Desktop tool for labelling 3D bounding boxes in point clouds.
- [Labelme](https://github.com/wkentaro/labelme) - Desktop image annotation tool for polygons, rectangles, circles, lines and points, with AI-assisted annotation.
- [VIA](https://www.robots.ox.ac.uk/~vgg/software/via/) - VGG Image Annotator, a standalone browser-based annotation tool for images, audio and video that runs without installation.
- [X-AnyLabeling](https://github.com/CVHub520/X-AnyLabeling) - Desktop annotation tool with model-assisted labelling for detection, segmentation, pose, rotated boxes and other tasks.
- [Xtreme1](https://github.com/xtreme1-io/xtreme1) - Annotation and data curation platform for images and 3D LiDAR point clouds, including LiDAR-camera fusion labelling.

## Logging, visualisation and evaluation

*Formats, viewers and metrics for recorded robot data and trajectories.*

- [evo](https://github.com/MichaelGrupp/evo) - Python package for evaluating odometry and SLAM trajectories, with absolute and relative pose error metrics and plotting.
- [Lichtblick](https://github.com/lichtblick-suite/lichtblick) - Visualisation and debugging tool for robotics data from ROS bags, MCAP files and live connections.
- [MCAP](https://github.com/foxglove/mcap) - Container file format for timestamped, multi-channel pub/sub and robotics data, with libraries in several languages.
- [PlotJuggler](https://github.com/PlotJuggler/PlotJuggler) - Desktop tool for visualising time series from ROS bags, log files and live streams.
- [Rerun](https://github.com/rerun-io/rerun) - SDK and viewer for logging and visualising multimodal robotics data such as images, point clouds, poses and time series.
- [rosbags](https://gitlab.com/ternaris/rosbags) - Pure Python library for reading, writing and converting ROS 1 and ROS 2 bag files without a ROS installation.

## Benchmarks and datasets

*Public sensor datasets and benchmark suites; many are non-commercial.*

- [4Seasons](https://cvg.cit.tum.de/data/datasets/4seasons-dataset) - Multi-season driving dataset with stereo images, IMU and ground-truth poses for visual odometry and relocalisation (CC BY-NC-SA 4.0, non-commercial).
- [DSEC](https://dsec.ifi.uzh.ch/) - Stereo event camera dataset for driving, with RGB cameras, LiDAR, GPS and disparity and optical-flow ground truth (CC BY-SA 4.0).
- [EuRoC MAV](https://www.research-collection.ethz.ch/handle/20.500.11850/690084) - Visual-inertial sequences recorded from a micro aerial vehicle with stereo images, IMU and ground-truth poses (in copyright, non-commercial use permitted).
- [Hilti SLAM Challenge](https://hilti-challenge.com/) - SLAM benchmark datasets recorded with handheld and robot-mounted multi-sensor rigs on construction sites (CC BY-NC-SA 3.0, non-commercial).
- [KITTI](https://www.cvlibs.net/datasets/kitti/) - Driving dataset and benchmarks for stereo, optical flow, visual odometry and 3D object detection (CC BY-NC-SA 3.0, non-commercial).
- [MLPerf Tiny](https://github.com/mlcommons/tiny) - Benchmark suite of reference models and harnesses for measuring inference performance and energy on microcontrollers and other low-power devices.
- [MSLS](https://www.mapillary.com/dataset/places) - Mapillary Street-level Sequences, a place recognition dataset of about 1.6 million images from 30 cities across seasons and times of day (CC BY-NC-SA, non-commercial).
- [Newer College](https://ori-drs.github.io/newer-college-dataset/) - Handheld LiDAR, stereo camera and IMU dataset recorded around an Oxford college, with survey-grade ground truth (CC BY-NC-SA 4.0, non-commercial).
- [Nordland subset](https://zenodo.org/records/4016653) - Summer and winter subset of the Nordland railway footage, 1,750 images per season, used for place recognition under seasonal change (CC BY 4.0).
- [Oxford RobotCar SDK](https://github.com/ori-mrg/robotcar-dataset-sdk) - Python and MATLAB tools, camera models and extrinsics for the Oxford RobotCar and Radar RobotCar datasets, recorded over a year of repeated routes in Oxford (CC BY-NC-SA 4.0, non-commercial).
- [TartanAir](https://theairlab.org/tartanair-dataset/) - Synthetic dataset for visual SLAM with stereo, depth, segmentation, optical flow and poses across varied simulated environments (CC BY 4.0).
- [TUM RGB-D](https://cvg.cit.tum.de/data/datasets/rgbd-dataset) - RGB-D sequences with motion-capture ground truth and evaluation tools for visual odometry and SLAM (CC BY 4.0).
- [TUM VI](https://cvg.cit.tum.de/data/datasets/visual-inertial-dataset) - Visual-inertial dataset with a photometrically calibrated stereo camera and IMU, indoors and outdoors (CC BY 4.0).
- [VPR-datasets-downloader](https://github.com/gmberton/VPR-datasets-downloader) - Scripts that download place recognition datasets such as Pittsburgh, Tokyo 24/7, Nordland and SF-XL and format them for common benchmarking code (each dataset keeps its own terms).

## Papers

*Papers behind the main methods, tools and benchmarks on this list.*

- [AnyLoc: Towards Universal Visual Place Recognition](https://arxiv.org/abs/2308.00688) - Paper showing that aggregated features from self-supervised foundation models give place recognition across indoor, aerial and underwater domains.
- [Event-based Vision: A Survey](https://arxiv.org/abs/1904.08405) - Survey of event camera principles, sensors, algorithms and applications.
- [FAST-LIO2: Fast Direct LiDAR-inertial Odometry](https://arxiv.org/abs/2107.06829) - Paper on direct registration of raw LiDAR points with an incremental k-d tree for LiDAR-inertial odometry.
- [KISS-ICP: In Defense of Point-to-Point ICP](https://arxiv.org/abs/2209.15397) - Paper showing that a simple point-to-point ICP pipeline with adaptive thresholds gives competitive LiDAR odometry.
- [NetVLAD: CNN architecture for weakly supervised place recognition](https://arxiv.org/abs/1511.07247) - Paper introducing the trainable VLAD aggregation layer and weakly supervised training from Street View time machine data.
- [ORB-SLAM3](https://arxiv.org/abs/2007.11898) - Paper describing the ORB-SLAM3 library for visual, visual-inertial and multi-map SLAM.
- [Past, Present, and Future of Simultaneous Localization And Mapping](https://arxiv.org/abs/1606.05830) - Survey of SLAM formulations, robustness, scalability and open problems.
- [VINS-Mono](https://arxiv.org/abs/1708.03852) - Paper describing a monocular visual-inertial state estimator with tightly coupled optimisation, relocalisation and pose-graph optimisation.
- [VPR-Bench](https://arxiv.org/abs/2005.08135) - Paper introducing an evaluation framework that quantifies viewpoint and appearance change for visual place recognition.
- [XFeat: Accelerated Features for Lightweight Image Matching](https://arxiv.org/abs/2404.19174) - Paper on a compact CNN for keypoint detection, description and matching on resource-limited hardware.

## Related lists

*Other curated lists that overlap with this one.*

- [Awesome Edge AI](https://github.com/wangxb96/Awesome-EdgeAI) - Papers and resources on data, model and system optimisation for edge AI, from an accompanying survey.
- [Awesome LIDAR](https://github.com/szenergy/awesome-lidar) - LiDAR manufacturers, datasets, point-cloud processing libraries and papers.
- [Awesome Robotics Libraries](https://github.com/jslee02/awesome-robotics-libraries) - Robotics libraries and software, including simulators, SLAM and planning.
- [Awesome SLAM Datasets](https://github.com/youngguncho/awesome-slam-datasets) - SLAM datasets grouped by sensor type, platform and environment.
- [Awesome Touch](https://github.com/linchangyi1/Awesome-Touch) - Tactile sensors, datasets, simulators and learning methods for manipulation.
- [Awesome Visual Place Recognition](https://github.com/gmberton/awesome-Visual-Place-Recognition) - Papers, code and datasets for visual place recognition.
- [Awesome Warehouse Simulation](https://github.com/darg-labs/awesome-warehouse-simulation) - Simulators, reinforcement-learning environments, multi-robot path finding and benchmarks for warehouses and intralogistics (maintained by the list authors).
- [Event-based Vision Resources](https://github.com/uzh-rpg/event-based_vision_resources) - Papers, code, datasets and hardware for event cameras.

## Disclosure

Darg Labs maintains this list and the six other lists in its physical-AI corpus, linked at the top. Entries marked "(maintained by the list authors)" are Darg Labs work: [aumrie](https://github.com/darg-labs/aumrie), under Perception models for edge devices, and the sibling list Awesome Warehouse Simulation, under Related lists. They are held to the same inclusion criteria as every other entry and are not given priority in ordering.

## Contributing

Contributions are welcome. Please read the [contribution guidelines](CONTRIBUTING.md) first. To suggest an entry without a pull request, use the [New entry form](https://github.com/darg-labs/awesome-edge-robot-perception/issues/new?template=new-entry.yml). Review and curation tasks that need no code are labelled [good first issue](https://github.com/darg-labs/awesome-edge-robot-perception/issues?q=is%3Aopen+label%3A%22good+first+issue%22) and are on the [Darg Labs roadmap](https://github.com/orgs/darg-labs/projects/1). Questions and ideas are welcome in [Darg Labs Discussions](https://github.com/orgs/darg-labs/discussions), where the [track threads](https://github.com/orgs/darg-labs/discussions/9) group contributor paths by topic.

## License

[![CC0](https://mirrors.creativecommons.org/presskit/buttons/88x31/svg/cc-zero.svg)](https://creativecommons.org/publicdomain/zero/1.0/)

To the extent possible under law, the contributors have waived all copyright and related rights to this list under [CC0-1.0](https://creativecommons.org/publicdomain/zero/1.0/). Linked projects and datasets keep their own licences.

---

<sub>A Darg Labs list · Scotland, UK · <a href="https://github.com/darg-labs">github.com/darg-labs</a> · part of the Darg Labs physical-AI corpus</sub>
