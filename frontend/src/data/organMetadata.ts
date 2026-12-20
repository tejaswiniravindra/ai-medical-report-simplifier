export type OrganId =
  | 'brain'
  | 'thyroid'
  | 'heart'
  | 'lungs'
  | 'liver'
  | 'kidneys'
  | 'blood'
  | 'skeleton';

export interface OrganMeta {
  id: OrganId;
  name: string;
  system: string;
  color: string;
  summary: string;
  relatedCategories: string[];
}

export const ORGAN_METADATA: Record<OrganId, OrganMeta> = {
  brain: {
    id: 'brain',
    name: 'Brain & Nervous System',
    system: 'Brain & Nervous System',
    color: '#A78BFA',
    summary:
      'Controls cognition, nerve signals, sensation, and motor coordination. Evaluated in Brain MRI/CT reports and Vitamin B12 panels.',
    relatedCategories: ['Radiology & Imaging', 'Vitamins & Minerals'],
  },
  thyroid: {
    id: 'thyroid',
    name: 'Thyroid Gland',
    system: 'Thyroid & Endocrine',
    color: '#00D9FF',
    summary:
      'Butterfly-shaped endocrine gland in the neck producing T3 and T4 hormones that regulate metabolism and energy.',
    relatedCategories: ['Thyroid Profile'],
  },
  heart: {
    id: 'heart',
    name: 'Heart & Major Vessels',
    system: 'Heart & Blood Vessels',
    color: '#FB7185',
    summary:
      'Muscular pump circulating oxygenated blood through arteries and veins. Linked to Lipid Profiles, Cardiac Markers, and Chest X-rays.',
    relatedCategories: ['Lipid Profile', 'Cardiac Markers', 'Electrolytes'],
  },
  lungs: {
    id: 'lungs',
    name: 'Lungs & Respiratory System',
    system: 'Lungs & Respiratory System',
    color: '#38BDF8',
    summary:
      'Paired spongy organs exchanging inhaled oxygen and exhaled carbon dioxide. Assessed in Chest X-rays and CT scans.',
    relatedCategories: ['Radiology & Imaging'],
  },
  liver: {
    id: 'liver',
    name: 'Liver & Gallbladder',
    system: 'Liver & Digestive System',
    color: '#F59E0B',
    summary:
      'Processes nutrients, filters substances, makes blood proteins like albumin, and produces bile. Linked to LFT and Abdominal Ultrasound.',
    relatedCategories: ['Liver Function', 'Digestive Enzymes'],
  },
  kidneys: {
    id: 'kidneys',
    name: 'Kidneys & Urinary System',
    system: 'Kidneys & Urinary System',
    color: '#34D399',
    summary:
      'Bean-shaped organs filtering waste products (creatinine, urea) and balancing fluids and electrolytes.',
    relatedCategories: ['Kidney Function', 'Urine Examination', 'Electrolytes'],
  },
  blood: {
    id: 'blood',
    name: 'Blood & Circulatory System',
    system: 'Blood & Circulatory System',
    color: '#EF4444',
    summary:
      'Red blood cells (haemoglobin), white blood cells, and platelets flowing through arteries and veins. Evaluated by CBC tests.',
    relatedCategories: ['Complete Blood Count', 'Inflammation', 'Coagulation'],
  },
  skeleton: {
    id: 'skeleton',
    name: 'Skeletal System',
    system: 'Skeletal System',
    color: '#E2E8F0',
    summary:
      'Skull, ribcage, and spinal column providing structural support and protecting vital organs. Linked to Spine MRI/X-ray, Calcium, and Vitamin D.',
    relatedCategories: ['Vitamins & Minerals', 'Radiology & Imaging'],
  },
};

