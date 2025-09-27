import sys, os
from types import SimpleNamespace

sys.path.append(os.path.abspath("D:\MTECH_NITW\MTECH_PROJECT\mace_ml\mace"))
import mace


from run_train import run

def build_args():
    args = SimpleNamespace()

    args.train_file = None
    args.valid_file = None
    args.test_file = None
    args.statistics_file = None 
    args.valid_fraction = 0.1
    args.config_type_weights = None
    args.compute_avg_num_neighbors = False
    args.atomic_numbers = [28, 13]
    args.mean = True
    args.std = True
    args.keep_isolated_atoms = False
    args.key_mapping = {"energy": "energy", "forces": "forces"}
    args.info_keys = {"energy": "r", "stress": None, "head": None}
    args.arrays_keys = {"forces": "R"}


    args.name = "Ni3Al_test"
    args.seed = 42
    args.device = "cpu"  # or "cpu"
    args.log_level = "INFO"
    args.log_dir = "./logs"
    args.distributed = False
    args.default_dtype = "float32"
    args.batch_size = 32
    args.valid_batch_size = 32
    args.num_workers = 4
    args.pin_memory = True
    args.lr = 0.001
    args.weight_decay = 0.0
    args.ema = False
    args.ema_decay = 0.999
    args.keep_checkpoints = 5
    args.start_swa = 10
    args.restart_latest = False
    args.clip_grad = 1.0
    args.swa = False
    args.save_all_checkpoints = False
    args.eval_interval = 100
    args.patience = 10
    args.error_table = "default"
    args.wandb = False
    args.plot = False
    args.plot_frequency = 10
    args.only_cueq = False
    args.enable_cueq = False
    args.lbfgs = False
    args.save_cpu = False



    args.hidden_irreps = None       
    args.num_channels = 64          
    args.max_L = 1                  
    args.num_bessel = 8             
    args.num_polynomial_cutoff = 5
    args.max_ell = 3                
    args.avg_num_neighbors = 12.0   
    args.r_max = 5.0                
    args.num_layers = 4             
    args.basis = "fourier"          
    args.bessel_basis = True
    args.basis_trainable = False


    args.max_num_epochs = 1000
    args.start_swa = 10
    args.swa = False
    args.eval_interval = 100
    args.patience = 10




    args.checkpoints_dir = r".\mace\mace\tools\checkpoint"
    args.results_dir = "./results"
    args.model_dir = "./models"
    args.downloads_dir = "./downloads"


    args.model = "AtomicDipolesMACE"


    args.heads = repr({
    "main_head": {
        "train_file": ["Vjtrain.xyz"],
        "valid_file": ["Vjvalid.xyz"],
        "test_file": ["Vjtest.xyz"],
        "statistics_file": None,
        "config_type_weights": None,
        "valid_fraction": 0.1,
        "keep_isolated_atoms": False,
        "key_mapping": {"energy": "energy",  "forces": "forces"},
        "info_keys": {"energy": "r",  "stress": None,  "head": None},
        "arrays_keys": {"forces": "R"},
        "head_name": "main_head",
        "atomic_numbers": "[28, 13]",
        "E0s": "average"
       }
    })



    args.work_dir = "./"
    args.seed = 42
    args.force_mh_ft_lr = False
    args.foundation_model = None
    args.pt_train_file = None
    args.multiheads_finetuning = False
    args.E0s = "average"
    args.foundation_head = None
    args.foundation_model_elements = False
    args.skip_evaluate_heads = ""
    args.test_dir = None
    args.multi_processed_test = False

    return args


if __name__ == "__main__":
    args = build_args()
    run(args)
